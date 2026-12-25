"""twine-kitten: one of the Kansas series, for 18 June 2028. The giant ball of sisal twine at Cawker City, as high as a shed roof, under its open shelter; a very small kitten has found the loose end, crouches, pounces and pulls with all its might, and the ball does not move at all. For a 64x64 LED panel.

The picture. Afternoon, cool shade under a plain roof on posts, and behind it a blazing strip of ripe wheat and short grass under a pale sky. The ball fills the right half of the panel and nearly touches the roof: straw gold, wound in belts that cross in several directions, light at the upper left, dark at the lower right, a flat foot and a few frayed ends. In front of it, alone on the bare floor, a grey kitten with white paws and the end of the string in its teeth. Far off at the left, against the bright field, stand a father in a blue shirt and a small girl in a yellow dress, hand in hand.

The story (48 frames, on a three-frame beat, 32 poses), told from the first wiggle. The kitten lies low and its hindquarters wiggle. It leaps, comes down on the end of the string, picks it up and walks backwards until the string is straight. It tugs twice, then lies back with all four paws braced and pulls as hard as it can. The ball does nothing. The mouth lets go, the kitten sits down hard on its behind with both forepaws thrown up, brings them down, looks up, looks up higher, and washes a paw as if it had never wanted that string. While it pulls, the girl far off leans on her father's hand toward the ball in the same way, and the father does not move either. The film opens in the hardest pull.

How the loop closes. The string has sprung back to where it lay, since the ball never gave any of it. When the washing is done the kitten sees the end again, and crouches. That a kitten forgets is the licence of the loop.

The face. The light text pair stands on the dark underside of the roof, an even tone from the top down; nothing changes above row 28 between columns 10 and 54. The art version lies seven rows higher and shows the rafters, the tin roof with a strip of sky, and sunlit grass before the slab.

Facts, each from a page that was read. Kansas Sampler Foundation: in September 2009 the ball had 7,974,454 feet of twine and weighed 19,198 pounds; it was moved under a shelter in 1961; visitors may add twine, and a twine-a-thon is held on the third weekend of August. KCUR public radio, 2022: more than 27,000 pounds and 8.5 million feet, and visitors wind on a piece of their own. Motor1: more than 11 feet tall, about 46 feet round, begun with baling twine left over from hay bales. Food and Agriculture Organization: sisal is a relative of the agave, and farm twine was long its largest use. Journal of Feline Medicine and Surgery, 2019: kittens weigh 1.02 kg on average at eight weeks. Cats Protection, St Albans: 28 cm long at eight weeks.

Not found: a page of the state's tourism office that could be opened, and a measured drawing of the shelter. The shelter here is a design of its own, without the real one's signs.

Sizes. 46 feet round is 4.5 m across, drawn 34 px wide, 7.6 px to the metre; 11 feet is 3.4 m high, drawn 30 px, 8.9 px to the metre. A kitten of 28 cm would be between two and three pixels; it is drawn nine, about four times life, because it has to be seen. The father is 14 px and the girl 11, smaller than the ball's scale would make them, since they stand well behind it. The string has 18 px in every pose.

Where it departs from life. The kitten's size, the thickness of the string, which would be far less than a pixel, and the roof, which is lower over the ball. Nobody is a real person, and there is no lettering.

Set here for the series: `ball`, a round wound in flat belts, each given by the axis it goes round, its distance from the middle and its width; `rope`, a string of a fixed number of pixels from a fixed point to any end, straight, hanging or lying on the floor, which stops the build when the end is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'twine-kitten'
FRAMES, SPEED = 48, 200
META = {"title": "The End of the String", "category": "cartoon",
        "description": "Afternoon shade in a small Kansas town, and under a plain roof sits a ball of sisal twine as high as the shed it lives in. A very small kitten has found the loose end. It crouches, wiggles, pounces and pulls with all its might. The ball does nothing. The kitten sits down, looks all the way up, washes a paw as if it had never wanted that string, and then it sees the end again. "
                       "#kansas #kitten #twine #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_ripewheat': pk.make_ramp(['#5A3420', '#9A6426', '#D09430', '#E8BC54', '#F6DC92', '#FFF8DC']),
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_doorlight': pk.make_ramp(['#1A1820', '#38302E', '#6C5C4C', '#AE9A7C', '#ECDCB4', '#FFFCEA']),
    'ks_concrete': pk.make_ramp(['#2C2A3C', '#54505E', '#86807E', '#B8A894', '#E4CCA4', '#FFF2D0']),
    'ks_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'ks_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_frostearth': pk.make_ramp(['#3E2C38', '#6A4C44', '#9A7858', '#C8AC80', '#E8D8B0', '#FFF6DC']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_doorlight', 'ks_concrete', 'ks_icemorning')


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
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
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- where things stand: UP is how many rows the art version lies higher than the face
UP = 7
TWINE = 'ks_straw'

# ---- the ball. Each band is a flat belt wound round it: the axis it goes round, how far from the middle it lies, its half width
BANDS = ((.75, .55, .36, 0, 1), (-.43, .83, .6, -.42, .27), (.4, .78, .37, .42, .26), (.13, 1.14, .34, .33, .34), (1.02, .32, .49, -.31, .27),
         (-.83, .47, .41, -.36, .25), (.73, -.05, .19, -.13, .21), (-.39, .88, .22, .11, .22), (.52, .97, .23, 0, .21), (.21, .93, .39, -.02, .23))
#      a few ends that have come loose along its foot: column, row, step
FRAY = (52, 56, 4), (53, 57, 5), (54, 57, 4), (57, 54, 3), (58, 55, 4), (59, 55, 3.4), (46, 57, 4.6), (45, 57, 5)
#      the one that is long enough for a kitten: the last of it on the ball, a light strand that stays where it is
LAST = (33, 51, 7), (32, 51, 7.6), (31, 52, 7.6), (30, 53, 7.6)


def ball(T, cx, top, rx, ry):
    """Its foot is flat: the lowest seventh of the round is missing."""
    foot = top + int(ry * 1.8)
    x, y = (XX + .5 - cx) / rx, (YY + .5 - top - ry) / ry
    r = np.hypot(x, y)
    on = (r + .02 * np.sin(np.arctan2(y, x) * 9) < 1) & (YY <= foot)
    z = np.sqrt(np.clip(1 - x * x - y * y, 0, 1))
    s = 4.7 - 1.5 * x - 1.5 * y + .5 * (z - .6) - 1.0 * np.clip(r - .8, 0, 1) * 5 * ((x + y) > -.3)
    strand = np.zeros((N, N))
    for i, (a, b, c, at, w) in enumerate(BANDS):
        n = np.hypot(np.hypot(a, b), c)
        d = (a * x + b * y + c * z) / n - at
        m = np.abs(d) < w
        k = np.floor(d * rx / 1.55)
        t = np.where(k % 2 == 0, .55, -.55) + .25 * (_hash(k, i, 3) - .5)
        t = np.where(d > w - .07, -1.7, np.where(d < .1 - w, t + .5, t))
        strand = np.where(m, t, strand)
    T.put(on, TWINE, whole(np.clip(np.maximum(s, 3) + strand, 2.5, 7.4), 2))
    for x0, y0, tone in FRAY + LAST:
        T.dot(x0, y0 - 56 + foot, TWINE, tone)
    return on


# ---- the shelter, the field behind it and the floor
FLOOR = 'ks_frostearth'
SOLE = 60                                                                       # the row the kitten's paws stand on


def ground(T, art):
    u = UP if art else 0
    y = YY + u
    T.put(y < 64 + u, 'ks_doorlight', whole(np.interp(y, (0, 12, 25, 31), (1.0, 1.4, 2.0, 2.2)), 4))
    T.put(y >= 31, 'ks_icemorning', whole(np.interp(y, (31, 36), (6.6, 8.4)), 4))
    trees = 35 - (vn(XX, 0 * XX, 4, 5) > .5)
    T.put(y >= trees, 'ks_shortgrass', 3)
    T.put(y >= 36, 'ks_ripewheat', whole(np.interp(y, (36, 41), (7.8, 6.6)), 2))
    T.put(y >= 42, 'ks_shortgrass', whole(np.interp(y, (42, 47), (6.4, 5.4)) + .9 * (vn(XX, y * 2, 3, 9) - .5), 2))
    T.put(y >= 48, FLOOR, 1.4)
    T.put(y >= 49, FLOOR, 2.1)
    for x in (23, 24):                                                          # the far post, and the eave it carries
        T.put((XX == x) & (y >= 30) & (y <= 49), 'ks_maplebark', 3.4 if x == 23 else 2.4)
    T.put((y == 50) & (XX >= 22) & (XX <= 25), FLOOR, 1.2)
    T.put((y >= 29) & (y <= 30), 'ks_doorlight', np.where(y == 30, 1.0, 2.2))
    if not art:
        return
    for k in range(-5, 6):                                                      # rafters running from the front eave to the far one
        x = 32.5 + k * (6.4 + 3.6 * (29 - y) / 14)
        T.put((np.abs(XX + .5 - x) < .5) & (y < 29), 'ks_doorlight', 2.6)
    T.put(YY < 9, 'ks_steel', 7)
    T.put(YY < 4, 'ks_icemorning', 5)
    T.put(YY == 4, 'ks_steel', 8.6)
    T.put((YY == 8), 'ks_steel', 4)
    T.put(YY >= 58, 'ks_shortgrass', whole(6.4 + 1.2 * (vn(XX, YY * 1.6, 2.6, 21) - .5), 2))
    T.put(YY == 57, 'ks_concrete', 7)


def posts(T, art):
    """The two near posts, at the picture's edges, each on the same square foot."""
    top, foot = (9, 57) if art else (0, 62)
    for x0 in (0, 62):
        for i, s in enumerate((4.0, 2.6)):
            T.put((XX == x0 + i) & (YY >= top) & (YY <= foot), 'ks_maplebark', s)


# ---- the string: N_STRING pixels from the ball to its end in every pose, each touching the next. Rows as on the face
N_STRING = 18
HOLD = (29, 53)                                                                 # where it leaves the ball
REST = ((29, 53), (29, 54), (29, 55), (28, 56), (28, 57), (28, 58), (27, 59), (26, 60), (25, 61), (24, 61), (23, 60), (22, 59), (21, 58), (20, 58), (19, 59), (19, 60), (18, 61), (17, 61))


def rope(end, n=N_STRING):
    """The way of a string of n pixels from the ball to `end`: straight when that is as far as it goes, else hanging, and lying on the floor where it would hang lower."""
    (x0, y0), (x1, y1) = HOLD, end
    for sag in np.arange(0, 24, .25):
        t = np.linspace(0, 1, 600)
        x = x0 + (x1 - x0) * t
        y = np.minimum(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t) * (1.25 - .5 * t), 61)
        way = []
        for p in zip(np.round(x).astype(int).tolist(), np.round(y).astype(int).tolist()):
            if way and p == way[-1]:
                continue
            if len(way) > 1 and max(abs(p[0] - way[-2][0]), abs(p[1] - way[-2][1])) == 1:
                way.pop()                                                       # no corner pixel where a slant will do
            way.append(p)
        if len(way) == n:
            return tuple(way)
        if len(way) > n:
            break
    raise ValueError(f'a string of {n} pixels does not end at {end}')


# ---- the kitten, facing right: twelve columns, the last row on the floor
FUR = 'ks_donkeygrey'
COAT = {'g': (FUR, 6.3), 'G': (FUR, 4.4), 'w': (FUR, 9.6), 'W': (FUR, 8), 'e': ('ks_hair', .2), 'n': ('ks_skinlight', 4.4)}
CAT = {
    'wig0': ('.G..........', '.g..........', '.ggg.g..g...', '.gGgGggggg..', '.gggGgggeg..', '.gGggggwwn..', '..gG.gggww..', '..wW..wwWW..'),
    'wig1': ('G...........', 'g...........', 'ggg..g..g...', 'gGgGgggggg..', 'gggGggggeg..', 'gGgggggwwn..', '.gG..gggww..', '.wW...wwWW..'),
    'up': ('......g..g..', '......ggggg.', 'G.....gggeg.', '.g.gGgggwwn.', '..gGgggggww.', '..ggg...GGWW', '.ggG........', '.wW.........'),
    'air': ('G.....g..g..', '.g....ggggg.', '.gGgGggggeg.', '.ggggggwwwn.', 'gGg...ggggww', 'wW......GGWW'),
    'land': ('.G..........', '.gg.........', '.gGg.g..g...', '.ggGgggggg..', '.gGgggggeg..', '.gG.ggggwn..', '.gG..ggwwG..', '.wW...wwWW..'),
    'have': ('.G...g..g...', '.g...ggggg..', '.gg..gggeg..', '..gGgGgwwn..', '..ggggggww..', '..gggggww...', '..gG..gG....', '..wW..wW....'),
    'back': ('.G...g..g...', '.g...ggggg..', '.gg..gggeg..', '..gGgGgwwn..', '..ggggggww..', '..gggggww...', '.gG....gG...', '.wW....wW...'),
    'tug1': ('....g..g....', 'G...ggggg...', 'g...gggeg...', 'gg..ggwwn...', '.gGgGggww...', '.ggggggw....', '.gGG..ggG...', '.wW....wwW..'),
    'tug2': ('...g..g.....', '...ggggg....', 'G..gggeg....', 'g..ggwwn....', '.gGgGgww....', '.gGggggwG...', '.gggggG.gG..', '..wwW...wwW.'),
    'tug3': ('............', 'g..g........', 'ggggg.......', '.ggegn......', '.gggww......', 'GgGgggwG....', 'g.gGgggggG..', '..ggggwW.wW.'),
    'fall': ('.g...g......', '.ggggg.ww...', '.gggeggg....', '.ggwwngGGwW.', '..gwwwgg....', '.gwwwwwgg...', 'gggwwwwggwW.', 'G.ggwwggwwW.'),
    'down': ('..g...g.....', '..ggggg.....', '..gggeg.....', '..ggwwngww..', '..gwwwgg....', '.ggwwwgGGwW.', 'g.gwwwggg...', 'G.gggwwwwwW.'),
    'sit': ('...g..g.....', '...ggggg....', '...gggeg....', '...ggwwn....', '..gGgww.....', 'G.gGggwg....', 'g.gGgggg....', '.ggggwwwW...'),
    'look1': ('..g..g......', '..ggggg.....', '...ggegn....', '...gggww....', '..gGgww.....', 'G.gGggwg....', 'g.gGgggg....', '.ggggwwwW...'),
    'look2': ('..g.ggn.....', '..gggegw....', '.gggggww....', '...gggw.....', '..gGggg.....', 'G.gGggwg....', 'g.gGgggg....', '.ggggwwwW...'),
    'lick0': ('............', '...g..g.....', '...ggggg....', '...ggggg....', '..gGgewn....', 'G.gGggwww...', 'g.gGgg.Gg...', '.ggggwW.....'),
    'lick1': ('............', '...g..g.....', '...ggggw....', '...ggeww....', '..gGgwwg....', 'G.gGgg.g....', 'g.gGgggG....', '.ggggwW.....'),
    'see': ('............', '....g..g....', '....ggggg...', '...ggggeg...', '..gGgggwn...', 'G.gGggww....', 'g.gGgggg....', '.ggggwwwW...'),
}
#      the story, counted from the first wiggle; the loop opens at pose OPEN, in the hardest pull. Pose: (how it stands, its left column, where the string ends)
OPEN = 14
LIES = 'lies'
STORY = {0: ('wig0', 4, LIES), 1: ('wig1', 4, LIES), 2: ('wig0', 4, LIES), 3: ('wig1', 4, LIES), 4: ('wig0', 4, LIES), 5: ('up', 5, LIES), 6: ('air', 7, LIES), 7: ('land', 8, LIES),
         8: ('have', 8, (18, 57)), 9: ('back', 5, (15, 57)), 10: ('tug1', 3, (12, 57)), 11: ('tug2', 4, (12, 57)), 12: ('tug1', 3, (12, 57)), 13: ('tug2', 4, (12, 57)), 14: ('tug3', 6, (12, 57)),
         17: ('fall', 3, (15, 59)), 18: ('down', 3, LIES), 19: ('sit', 4, LIES), 20: ('look1', 4, LIES), 21: ('look2', 4, LIES), 23: ('lick0', 4, LIES), 24: ('lick1', 4, LIES), 25: ('lick0', 4, LIES), 26: ('lick1', 4, LIES),
         27: ('lick0', 4, LIES), 28: ('sit', 4, LIES), 29: ('see', 4, LIES), 31: ('wig0', 4, LIES)}


def string(q):
    end = at_pose(STORY, q)[2]
    way = REST if end == LIES else rope(end)
    if len(way) != N_STRING or any(max(abs(a[0] - b[0]), abs(a[1] - b[1])) != 1 for a, b in zip(way, way[1:])):
        raise ValueError(f'the string is broken or has another length at pose {q}')
    return way


def twine(T, q, u):
    way = string(q)
    for x, y in way:                                                            # its shadow, where it lies or hangs near the floor
        if y >= 55:
            T.dot(x, y - u + 1, FLOOR, 1.2)
    for x, y in way:
        T.dot(x, y - u, TWINE, 7.6)


def kitten(T, q, u):
    how, x, _ = at_pose(STORY, q)
    rows = CAT[how]
    lift = {'air': 3}.get(how, 0)
    for i in range(12):
        if any(r[i] != '.' for r in rows[-3:]):
            T.dot(x + i, SOLE - u + 1, FLOOR, 1.2)
    T.sprite(rows, x, SOLE - u - lift, COAT)


# ---- the two far off
DARK = ('ks_skincoffee', 4.7)
FATHER = {'h': ('ks_hair', .6), 's': DARK, 'S': ('ks_skincoffee', 3.9), 'e': ('ks_hair', 0), 'b': ('ks_shirtblue', 4.2), 'B': ('ks_shirtblue', 3), 't': ('ks_denim', 1.6), 'T': ('ks_denim', 2.6), 'k': ('ks_hair', 3), 'K': ('ks_hair', 4)}
GIRL = {**FATHER, 'b': ('ks_cloth_yellow', 6.4), 'B': ('ks_cloth_yellow', 5), 'k': ('ks_cloth_teal', 4), 'K': ('ks_cloth_teal', 5)}
HIM = ('.hhhh.', 'hhhhss', 'hhhses', '.hsssss', '.sssss.', '..SS..', '.bbbb.', '.bbbb.', '.bbbb.', '.bbbb.', '.tt.T.', '.tt.T.', '.tt.T.', '.kk.KK')
HER = {0: ('..hhhh..', '..hhhss.', 'hhkhses.', 'hh.hssss', '...ssss.', '...SS...', '..bbb...', '..bbb...', '.bbbbb..', '..s.S...', '..k.K...'),
       1: ('...hhhh..', '...hhhss.', '.hhkhses.', '.hh.hssss', '....ssss.', '....SS...', '..bbbb...', '..bbb....', '.bbbb....', '..s.S....', '..k.K....'),
       2: ('.....hhhh..', '.....hhhss.', '...hhkhses.', '...hh.hssss', '......ssss.', '.....SS....', '....bbb....', '...bbb.....', '.bbbbb.....', '..s.S......', '.k..K......')}
PULLS = {0: 0, 11: 1, 13: 2, 18: 1, 20: 0}


#      arms from the shoulder to the hand, the first letters sleeve: his five pixels, hers four; the two hands touch at her shoulder's height
HIS_ARM = {0: ((8, 40), (8, 41), (8, 42), (9, 42), (9, 43)), 2: ((8, 40), (8, 41), (9, 41), (9, 42), (9, 43))}
HER_ARM = {0: ((11, 43), (11, 44), (10, 44), (10, 43)), 2: ((13, 43), (12, 43), (11, 43), (10, 43))}


def visitors(T, q, u):
    lean = at_pose(PULLS, q)
    T.sprite(HIM, 3, 47 - u, FATHER)
    T.sprite(HER[lean], 10, 47 - u, GIRL)
    for way, who, sleeve in ((HIS_ARM[lean // 2 * 2], FATHER, 2), (HER_ARM[lean // 2 * 2], GIRL, 1)):
        for i, (x, y) in enumerate(way):
            T.dot(x, y - u, *who['B' if i < sleeve else 's'])


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    u = UP if art else 0
    ground(T, art)
    visitors(T, q, u)
    T.put((((XX - 45.5) / 18.5) ** 2 + ((YY - 56.5 + u) / 3) ** 2 < 1), FLOOR, 1.0)
    ball(T, 44, 27 - u, 17.2, 16.6)
    posts(T, art)
    twine(T, q, u)
    kitten(T, q, u)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'twine and kitten')


if __name__ == '__main__':
    skies = {'under the roof': [(y, pk.shade('ks_doorlight', s)) for y, s in ((0, 1.0), (12, 1.4), (25, 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
