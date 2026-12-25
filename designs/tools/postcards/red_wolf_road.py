"""red-wolf-road: a pair of red wolves on a farm track at blue hour; the first stops with a paw in the air to hear a frog, the second bumps into it, and the step that follows silences every frog in the ditch; for the North Carolina series, held for 5 April 2029, on a 64x64 LED panel.

The picture. A wide level field under a deep blue evening, its low furrows running together at the horizon, with the last pale band low in the west and one early star. On the right stands a dark ragged wood whose first trees and bushes come forward to a pale dirt track. In front of the track a ditch holds the colours of the sky, and on its near bank sits one small frog. On the track are two whole animals, small, with deep chests, long straight muzzles, wide-set big ears and full dark-tipped tails that hang clear of the legs, each with a narrow orange collar round the neck: the first greyer with a dark saddle, the second redder and paler.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The frog calls: its throat swells and a flat ring goes out over the water. The first wolf has stopped to listen and holds one forepaw off the ground. The second trots up with its nose low and its mind elsewhere, and bumps softly into it. The first is pushed a step on, the paw comes down, and that one step is enough: throat flat, the last ring fades, and the water lies empty. The first turns its head and looks back at the second, whose ears go back. Both wait. Then a frog that nobody sees dares to begin, far to the left; the ears turn that way, those of the second at once, those of the first a moment later; the near one answers, and the ears come round again, again not together. Now they trot off, softly this time, and the frogs sing on.

How the loop closes. They go in behind the first trees at the right. For a second the field is empty and there are only the two frogs and their rings. Then the pair comes along the track again from the left, one ahead, and the frog that calls beside the track stops the first one in its place.

The face. Clock and date stand on the plain blue of the high sky, with the light text pair. Below row 28 lie the band in the west, field, wolves, track and ditch, the animals and the frog in the size they have on the art version; only one tall pine at the edge, clear of the digits, stands higher. The art version is the same drawing five rows up, with a taller wood, long thin cloud in the west and more of the near bank.

Facts, from pages that were read. The U.S. Fish and Wildlife Service: adult and subadult red wolves of the wild population in eastern North Carolina are fitted with bright orange collars with orange reflective material, so that people can tell them from coyotes; litters were born on the Alligator River refuge in early April; the refuge asks visitors to stay out of fields under cultivation and says that the open fields give food and habitat to wildlife. The Wolf Conservation Center: about 26 inches at the shoulder and about 4 feet from nose to tail tip, reddish behind the ears and along neck and legs, dark along the back. The North Carolina Wildlife Resources Commission: grey or black on back and tail tip, long legs, most active around dawn, dusk and early evening; spring peepers live in most of the state and call most frequently from November to April. Wikipedia: ears larger in proportion than a coyote's, long slender limbs, farmland among the habitats used in northeastern North Carolina. The herpetology program of the University of Georgia: a spring peeper is rarely longer than an inch and breeds in ponds and ditches, among other places. Ask a Naturalist: frogs may quickly stop calling when they sense vibration in the ground.

Sizes, at some 12 px to the metre. The wolves are 17 px long with the tail, 1.4 m, the middle of the 4 to 5 feet that the state commission gives, and 8 px at the shoulder, 0.66 m. The strip of track is 5 to 6 rows deep.

Where it departs from them. The frog is 9 px long; at the scale of the wolves a peeper is a third of a pixel, so it is some thirty times too large, to be seen at all, helped a little by sitting nearer to us. It is green, where most peepers are tan or brown, so that nobody takes it for a mouse. The rings are far larger than a frog makes. Real frogs keep silent longer than two seconds, and would not sing on so readily beside trotting wolves. Field, track, wood and animals are our own and copy no real place and no photograph.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-wolf-road'
FRAMES, SPEED = 48, 200
META = {"title": "The Red Wolves", "category": "nature",
        "description": "Blue hour over a wide farm field by the Alligator River refuge in North Carolina. A pair of red wolves in bright orange collars comes along the dirt track, and the first stops with one paw in the air, because a frog is calling from the ditch. The second is looking elsewhere and bumps softly into it. Down comes the paw, and every frog falls silent. The two wait, ears turning, until the singing starts again, and then trot off along the edge of the dark wood. "
                       "#northcarolina #redwolf #wildlife #bluehour #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_wolfhour': pk.make_ramp(['#0E1836', '#1E305C', '#3C5488', '#7482A4', '#B4A6AE', '#EED6BC']),
    'nc_wolfred': pk.make_ramp(['#1E1A26', '#443A3E', '#74584E', '#A07E6A', '#D0B092', '#F6E8D0']),
    'nc_wolfsaddle': pk.make_ramp(['#1A1824', '#3C363E', '#685A56', '#9A8674', '#CEBCA2', '#F4EAD6']),
    'nc_duskdirt': pk.make_ramp(['#262632', '#4A4850', '#746E70', '#A2988E', '#CEC0A8', '#F2E8D0']),
    'nc_bluefield': pk.make_ramp(['#101C2C', '#223A44', '#44605C', '#78887A', '#B2B49A', '#E8E4C8']),
    'nc_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'nc_crackglow': pk.make_ramp(['#4A1016', '#9A2214', '#E2520E', '#FF9420', '#FFD468', '#FFF8D8']),
    'nc_summitfir': pk.make_ramp(['#0C1A22', '#183230', '#2E5044', '#587664', '#98AC98', '#E2E8DA']),
})
# drawn in quarter steps
FINE = ('nc_wolfhour',)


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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan of each version. Rows are those of the face; the art version is the same drawing UP rows higher
UP = {True: 5, False: 0}
HORIZON, TRACK, WATER = 37, 52, 58                                            # the field's horizon; the row the paws stand on; the middle of the ditch
SKY = {False: ((0, .8), (12, 1.4), (25, 2.5), (28, 3.6), (31, 6.0), (34, 8.2), (37, 9.4)),
       True: ((0, 1.6), (8, 2.4), (16, 3.6), (23, 5.4), (28, 7.4), (32, 8.8))}


def at_pose(table, p):
    """The entry of a table {pose: value} that holds at pose p."""
    return table[max(k for k in table if k <= p)]


# ---- the place
def line_at(x, line):
    """The height of a line of (column, row) points at column x."""
    return np.interp(x, [a for a, _ in line], [b for _, b in line])


def rows_of(art):
    """The rows of the face, for each pixel of this version."""
    return YY + UP[art]


def sky(T, art):
    T.put(YY >= 0, 'nc_wolfhour', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:                                                                   # long thin cloud, lit from below, and the first star
        for x0, x1, y, much in ((3, 21, 20, .8), (9, 17, 21, 1.2), (24, 38, 24, .7), (0, 9, 27, .8)):
            T.step[box(x0, y, x1, y)] += much
    T.dot(6, 9, 'nc_wolfhour', 9)


def field(T, art):
    """A wide level field: broad soft patches, and low furrows that run together at the horizon."""
    y, r = rows_of(art), HORIZON
    d = np.clip(y - r, .5, None)
    s = 5.4 - .5 * np.clip(d / 14, 0, 1.4) + .5 * (vn(XX / 11, y / 1.7, 1.0, 31) > .62)
    off = np.abs(np.mod((XX - 13) / (d + 2) / .7 + .5, 1) - .5) * .7 * (d + 2)    # columns to the nearest furrow
    s = s - .8 * ((off < .5 * np.maximum(1, np.abs(XX - 13) / (d + 2))) & (d > 3))
    T.put(y >= r, 'nc_bluefield', whole(s, 2))
    far = r - np.round(.2 + 1.6 * vn(XX / 1.9, 0 * XX, 1.0, 47))                     # far trees along the horizon
    T.put((y >= far) & (y <= r), 'nc_bluefield', 2.2)


def edge(x, base, much, seed):
    """An uneven level edge round row `base`."""
    return np.round(base + much * (vn(x / 3.5, 0 * x, 1.0, seed) - .5))


def track(T, art):
    """Pale dirt with two wheel lines and a worn grass strip between them."""
    y = rows_of(art)
    bow = np.round(.9 * np.sin((XX - 6) / 17))
    top, low = edge(XX, 48.4, 1.3, 51) + bow, edge(XX, 54, 1.4, 52)
    T.put((y >= top) & (y <= low), 'nc_duskdirt', 6.5)
    for row in (top + 1, 0 * top + 53):                                       # none runs behind the paws' rows, where legs would cross it
        on = (y == row) & (vn(XX / 6, y, 1.0, 54) > .22) & ((y < 50) | (y > 52))
        T.put(on, 'nc_duskdirt', 5.6)


def ditch(T, art):
    """The ditch holds the low sky; dark banks, and the wood upside down at the right."""
    y = rows_of(art)
    top, low = edge(XX, 55.4, 1.2, 61), edge(XX, 60.6, 1.6, 62)
    T.put((y > 53) & (y >= top - 1), 'nc_bluefield', 2.6)
    wet = (y >= top) & (y <= low)
    T.put(wet, 'nc_wolfhour', whole(np.interp(y, (55, 61), (7.6, 5.0)), 4))
    shade = 47 + np.array([1, 3, -1, 0, 2, -2, 1, 3])[(y - 54).astype(int) % 8]        # the wood upside down, its edge uneven from row to row
    T.put(wet & (XX > shade), 'nc_bluefield', whole(.7 + .5 * (vn(XX / 5, y / 1.3, 1.0, 65) > .55), 2))
    for x0, x1, row in ((52, 57, 56), (46, 50, 58), (59, 62, 59)):            # level lines of light that belong to the water
        T.put(wet & (y == row) & (XX >= x0) & (XX <= x1), 'nc_wolfhour', 3.8)
    T.put(y > low, 'nc_bluefield', whole(2.0 + .5 * (vn(XX / 5, y / 1.5, 1.0, 64) > .6), 2))
    return wet


# ---- the wood: crowns as middle column, top row, half width, height; rows of the panel, for they differ by version
CROWNS = {False: ((27, 34.4, 3, 3), (31.5, 33.6, 2.6, 4), (36, 30.6, 2.8, 7), (41, 32, 2.8, 6), (45.4, 28.6, 2.9, 10), (50.4, 31, 2.8, 7), (55, 28, 3, 9), (61, 12, 3.6, 5), (63, 18, 5, 6), (61, 25, 5, 7)),
          True: ((27, 30, 3, 3), (32, 28, 3, 4), (37, 25, 3, 6), (42, 22, 3.5, 7), (46, 18, 3.4, 9), (51, 11, 3.6, 6), (52, 17, 5, 10), (60, 3, 4, 6), (58, 10, 5, 6), (62, 16, 6, 11))}
EDGE = ((22, 38), (44, 38.6), (64, 40))                     # where the far wood stands on the field


def crowns(T, art, foot):
    for i, (cx, top, w, h) in enumerate(CROWNS[art]):
        u = np.abs(XX - cx) / w
        t = top + h * u ** 1.6 + 2.0 * (vn(XX / 1.6, 0 * XX, 1.0, 80 + i) - .5)
        b = top + h + 1.5 - 1.2 * u + 1.5 * vn(XX / 1.4, 0 * XX, 1.0, 120 + i)
        on = (u <= 1) & (YY >= np.round(t)) & (YY <= b) & (rows_of(art) <= foot)
        T.put(on, 'nc_summitfir', whole(2.0 + .8 * (YY <= np.round(t) + 1) * (XX < cx + 1) - .5 * (YY > top + h - 1), 2))


def wood(T, art):
    y = rows_of(art)
    foot = np.round(line_at(XX, EDGE))
    for k, dark in ((1, 1.1), (2, .5)):                                       # its soft shade on the field
        T.step[(y == foot + k) & (XX > 24 + 2 * k)] -= dark
    under = foot - (np.interp(XX, (22, 26, 40, 48, 64), (1, 3, 7, 18, 23)) if art else np.interp(XX, (22, 26, 40, 64), (1, 2, 4, 8)))
    T.put((y <= foot) & (y >= under) & (XX > 24), 'nc_summitfir', whole(1.4 + .5 * (vn(XX / 1.5, y / 3, 1.0, 72) > .6), 2))
    crowns(T, art, foot)
    low = (y <= foot) & (y >= foot - 2 - (vn(XX / 2, 0 * XX, 1.0, 74) > .5)) & (XX > 25)
    T.put(low, 'nc_summitfir', np.where(np.isin(XX, (27, 31, 32, 36, 41, 45)), .4, 1.6))     # stems and undergrowth down to the ground
    for x, t in ((40, 38), (46, 36), (51, 36), (55, 34), (61, 16)):
        T.put((XX == x) & (YY >= t - UP[art]) & (y <= foot), 'nc_summitfir', .6)


# bushes at the foot of the first trees: middle column, top row, half width; rows of the face
BUSHES = ((49, 46, 3), (62, 36, 5), (54, 40, 4), (58, 44, 5), (51, 50, 6))


def near_trees(T, art):
    """The first trees of the wood, on this side of the track: whoever trots on goes in behind them."""
    y = rows_of(art)
    for x, w, t in ((52, 2, 26 if art else 33), (60, 2, 14)):
        T.put((XX >= x) & (XX < x + w) & (YY >= t - 5 * art * (x < 60)) & (y <= 55), 'nc_summitfir', np.where(XX == x, 1.8, .4))
    T.put((XX >= 48) & (y >= 47) & (y <= 55), 'nc_summitfir', .8)
    T.put((XX >= 53) & (XX <= 56) & (y >= 39) & (y <= 47), 'nc_summitfir', .9)      # no chink between the bushes
    for i, (cx, top, w) in enumerate(BUSHES):
        t = np.round(top + 5 * (np.abs(XX - cx) / w) ** 2.2 + 1.8 * (vn(XX / 1.5, 0 * XX, 1.0, 91 + i) - .5))
        on = (np.abs(XX - cx) <= w) & (y >= t) & (y <= 54 + 1.4 * vn(XX / 2, 0 * XX, 1.0, 92))
        T.put(on, 'nc_summitfir', whole(.9 + 1.3 * (y == t) + .6 * (y == t + 1) + .5 * (vn(XX / 1.6, y / 1.6, 1.0, 93 + i) > .68), 2))


# sedge on the near bank: column, foot, height
SEDGE = ((2, 64, 9), (6, 66, 7), (10, 65, 4), (17, 66, 4), (26, 65, 3), (47, 66, 4), (54, 66, 6), (59, 64, 7), (62, 65, 9))


def sedge(T, art):
    """Clumps of last year's sedge in front: a few blades that part from one foot, the longest with a pale tip."""
    for n, (x, y, h) in enumerate(SEDGE):
        for k, (lean, much) in enumerate(((-2.4, .6), (-.6, .85), (.7, 1), (3, .7))):
            tall = max(2, round(h * much))
            for j in range(tall):
                T.dot(x + lean * (j / h) ** 1.5 + k * 1.1 - 1.6, y - j - UP[art] // 2, 'nc_bluefield', (2.6, 3.6, 5.0, 3.2)[(k + n) % 4] - (j < 2) + (j == tall - 1))


# ---- the wolves, facing right. G saddle, g flank, o coat, d belly, a near ear, A far ear, m top of the muzzle, w jaw, p cheek, C collar
TRUNK = ['.GGGGGooo',
         'GGGggoooo',
         'ogggooooo',
         'ooddooooo',
         'oo...ooo.']
HEAD = ['.ooooo...',
        'ooooeommn',
        'Coopwwww.',
        'oCCooo...']
# the tips of the two ears over their bases, which stay: near ear on columns 1 and 2, far ear on 4 and 5
EARS = {'up': (1, 5), 'ahead': (2, 5), 'back': (0, 4), 'turn': (1, 5)}
LOW = ['.ooooo...',
       'oCooeommn',
       'oCopwwww.',
       'oCoo.....']
R, S = 'nc_wolfred', 'nc_wolfsaddle'
COAT = {'lead': dict(o=(R, 4.6), G=(S, 2.4), g=(S, 4.2), d=(S, 6.4), f=(S, 2.0), a=(R, 3.4), A=(R, 2.4), m=(R, 5.0), p=(R, 5.8), w=(S, 7.6), n=(S, 0), e=(S, 0), k=(S, .2)),
        'second': dict(o=(R, 5.8), G=(S, 3.6), g=(R, 5.0), d=(R, 7.4), f=(R, 2.6), a=(R, 4.2), A=(R, 3.2), m=(R, 6.2), p=(R, 7.0), w=(R, 8.4), n=(S, 0), e=(S, 0), k=(S, .6))}
HIP, SHOULDER, LEG = 1, 7, 4
# the tail by rows below the back: full in the middle, dark at the tip; hanging clear of the leg, and in the trot carried a pixel out
TAIL = {'hangs': ((-1, 1, 'G'), (-2, 2, 'G'), (-3, 3, 'G'), (-2, 3, 'G'), (-3, 4, 'k'), (-2, 4, 'G'), (-2, 5, 'k')),
        'streams': ((-1, 1, 'G'), (-2, 1, 'G'), (-2, 2, 'G'), (-3, 2, 'G'), (-3, 3, 'G'), (-2, 3, 'G'), (-3, 4, 'k'))}
# a trot by poses: for each diagonal pair the paw before or behind the joint, and how far it is off the ground
TROT = (((2, 0), (-2, 1)), ((-3, 0), (0, 1)), ((-2, 1), (2, 0)), ((0, 1), (-3, 0)))
PACE = 5


def leg(T, x, top, dx, up, ink):
    n = LEG - up
    for j in range(n):
        T.dot(x + round(dx * (j + 1) / n), top + j, *ink)


def wolf(T, who, x, foot, head='up', gait=None, paw=False):
    """x: the column of the rump, foot: the row of the paws; gait: a pose of the trot; paw: the near forefoot lifted."""
    ink = COAT[who]
    top, hang = foot - 7, foot - LEG + 1
    a, b = TROT[gait % 4] if gait is not None else ((0, 0), (0, 0))
    still = gait is None

    def hind(at, tone):                                                       # standing: the shank goes back from the knee to the hock, then down
        for j, i in enumerate((1, 1, 0, 0)):
            T.dot(x + at + i, hang + j, *tone)
    if still:
        hind(2, ink['f'])
    else:
        leg(T, x + HIP, hang, *a, ink['f'])
    leg(T, x + SHOULDER - paw, hang, *(b if not still else (0, 0) if paw else (2, 0)), ink['f'])
    for i, j, ch in TAIL['hangs' if still else 'streams']:
        T.dot(x + i, top + j, *ink[ch])
    if head == 'low':
        x0, y0, sheet, tips = 5, -1, LOW, EARS['up']
    else:
        x0, y0, sheet, tips = 5, -3, HEAD, EARS[head]
    for rows, i0, j0 in ((TRUNK, 0, 0), (sheet, x0, y0)):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r[::-1] if rows is sheet and head == 'turn' else r):
                if ch in ink or ch == 'C':
                    T.dot(x + i0 + i - 2 * (rows is sheet and head == 'turn'), top + j0 + j, *(ink[ch] if ch != 'C' else ('nc_crackglow', 5.4)))
    for c, tip, ch in ((4, tips[1], 'A'), (1, tips[0], 'a')):
        for i, j in ((c, -1), (c + 1, -1), (tip, -2)):
            T.dot(x + x0 + (6 - i if head == 'turn' else i), top + y0 + j, *ink[ch])
    if still:
        hind(0, ink['o'])
        T.dot(x, hang + 1, *ink['o'])                                         # the hock itself, two pixels wide
    else:
        leg(T, x + HIP, hang, *b, ink['o'])
    if paw:
        for i, j in ((1, 0), (2, 0), (2, 1)):
            T.dot(x + SHOULDER + i, hang + j, *ink['o'])
    else:
        leg(T, x + SHOULDER, hang, *a, ink['o'])


# ---- the story, by pose
STOP, NUDGED, STRIDE, TOUCH, WAIT = 30, 32, 19, 21, 14                        # the first one's place before and after the bump; where the second's trot leads, where it touches, and a step back from there
LEAD_EARS = {0: 'ahead', 2: 'back', 4: 'turn', 7: 'up', 9: 'back', 10: 'ahead', 12: 'up', 13: 'ahead', 20: 'ahead'}
SECOND_HEAD = {0: 'low', 3: 'back', 6: 'up', 8: 'back', 11: 'ahead', 13: 'back', 14: 'ahead', 20: 'low'}
GO = {'lead': 12, 'second': 13}                                               # the last pose in which each still stands
CALLS = {'near': (0, 10, 14, 18, 22, 26, 29), 'left': (8, 12, 16, 20, 24, 28)}  # the poses in which each frog begins a call


def pair(T, p, art):
    f = TRACK - UP[art]
    for who in ('lead', 'second') if p == 2 else ('second', 'lead'):              # at the bump the second comes up on the near side, nose and cheek on the other's flank
        go, gait, paw = GO[who], None, False
        if who == 'lead':
            x, paw = STOP if p < 2 else NUDGED - (p == 2), p < 2
            last = 32
        else:
            x, last = TOUCH if p < 3 else WAIT + 2 * (p == 3), 34
        if p > go and p < 22:
            x, gait = x + PACE * (p - go), p - go
        elif p > 20 or (who == 'second' and p < 2):
            q = p if p > 20 else p + 32
            x, gait = (STOP if who == 'lead' else STRIDE) - PACE * (last - q), q - last
        head = at_pose(LEAD_EARS if who == 'lead' else SECOND_HEAD, p)
        T.step[box(x, f + 1, x + 8, f + 1)] -= .8
        wolf(T, who, x, f, head, gait, paw)


FROG = {'still': ['..oo.....',
                  'ooeooo...',
                  'oooooooo.',
                  '.WWooHHoo',
                  '..f.oH.HH'],
        'calls': ['..oo.....',
                  'ooeooo...',
                  'oooooooo.',
                  '.wwwoHHoo',
                  '.WwwfH.HH']}
# a ring by its age in poses: level dashes as row, first and last column from its middle, and how much lighter than the water
RING = ((((0, -1, 1),), 1.6),
        (((-1, -2, 2), (0, -4, -4), (0, 4, 4), (1, -2, 1)), 1.4),
        (((-1, -4, -1), (-1, 1, 3), (0, -6, -6), (0, 6, 6), (1, -4, 0), (1, 2, 4)), 1.1),
        (((-2, -5, -2), (-2, 1, 4), (-1, 7, 7), (0, -9, -8), (1, 7, 8), (2, -6, -3), (2, 0, 4)), .8))


def frog(T, p, art):
    since = min((p - c) % BEATS for c in CALLS['near'])
    T.sprite(FROG['calls' if since < 2 and p != 2 else 'still'], 35, 61 - UP[art], dict(o=('nc_newleaf', .4), e=(S, 0), w=(S, 9.0), W=(S, 7.6), H=('nc_newleaf', 2.8), f=('nc_newleaf', 2.0)))


def rings(T, p, art, wet):
    """One flat ring on the water for each call: it opens, goes thin and is gone in four poses."""
    for who, cx, cy in (('near', 32, 57), ('left', 12, 58)):
        for c in CALLS[who]:
            age = (p - c) % BEATS
            for row, a, b in RING[age][0] if age < 4 else ():
                on = wet & box(cx + a, cy + row - UP[art], cx + b, cy + row - UP[art])
                T.step[on] += RING[age][1]


def scene(p, art):
    im, T = np.zeros((N, N, 3)), Tones()
    sky(T, art)
    field(T, art)
    wood(T, art)
    track(T, art)
    pair(T, p, art)
    near_trees(T, art)
    wet = ditch(T, art)
    rings(T, p, art, wet)
    sedge(T, art)
    frog(T, p, art)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the red wolves')


if __name__ == '__main__':
    walls = {'the blue hour': [(y, pk.shade('nc_wolfhour', s)) for y, s in SKY[False][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
