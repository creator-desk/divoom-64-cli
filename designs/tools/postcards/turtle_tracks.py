"""turtle-tracks: one of the Greece series, held for 10 June 2029. Sunrise on a wide beach on Zakynthos: two tracks beside each other, up from the sea and back down, a patch of turned sand where they meet, a volunteer who sets a low wooden frame round it, and a child who waves at the empty sea. For a 64x64 LED panel.

The picture. Just before the sun is up, from a little above. A violet sky that turns apricot at the right end of the horizon, a long low headland in blue, a calm pale sea, and a wide empty beach, cool at the water and warmer toward us. One broad strange track comes up out of the sea in a long curve and another goes back down beside it: a smooth strip with comma-shaped marks on both sides, set in turn left and right. They meet in a patch of lumpy turned sand. Round it stands a small fence, four short stakes of one height and four slats of pale wood. A young man with black hair tied back, in a teal T-shirt and blue shorts, kneels upright at its near corner, where the last stake is still to be set. Far down at the edge of the water stands a girl with fair hair in a long pale shirt over coral shorts. Who made the tracks is not in the picture, in no form. It was a loggerhead turtle, in the night.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The last stake has leaned over in the soft sand. He bends forward from the hips and reaches for it, and it stands upright in both his hands, one above the other. He straightens and looks up at the girl with one hand on the stake, and goes on. The girl waves at the sea, big and slow, waits with a hand on her hip, looks out from under her hand, and waves again with both arms. The sea does nothing. Then one ring opens on the smooth water, just where the tracks go in, and widens, and nothing is seen in its middle. She jumps, twice. He has seen it too, lifts a hand and waves.

How the loop closes. To wave he has let go of the stake, and it leans over again, slowly; he sees it and bends down to it, which is where the loop begins. The ring has widened until it is gone. Its last small wave runs a few rows up the sand over the lowest marks, which show through the thin water; it drains, the sand shines for a moment, and the marks are there as before.

The face. The light text pair stands on the dark violet top of the sky, plain down to the horizon at row 30. Beach, tracks, people and ring all lie below row 28, the girl at the right beside the date's end. In the art version the horizon is at row 16 and the tracks are nearly twice as long.

Facts, each from a page that was read. National Park Service, Everglades, on loggerhead tracks: a trail about three feet wide of comma-shaped flipper marks that alternate on the right and left sides, the middle wavy and smoothed, with no clear mark of a tail. United States Geological Survey, a photograph taken at dawn: tracks from the sea, a nesting depression in the middle, tracks back to the sea. A field guide to marine turtles of Queensland: the marks alternate, and the track is less than a metre wide. An article in Chelonian Conservation and Biology on Zakynthos: the beaches were walked early in the morning in search of tracks, from the middle of May or the beginning of June to autumn. An encyclopedia on the National Marine Park of Zakynthos: the females lay on the beaches of Laganas Bay at night, from May to August. So 10 June is within the season. Conservation Evidence, on a study in that bay: nests in places with visitors were covered with round cages of metal mesh, half a metre wide. A visitor's note on a walking site: nests there are often protected by a wooden scaffolding.

Not found in a page that could be opened: the size and the build of the wooden frames on Zakynthos. The one here, low and open, is our own.

Sizes. Near us about 9 px to the metre: a track 7 px or 0.8 m, the kneeling man 13 rows. The frame is 18 px wide, about 2 m, and larger than life, so that the turned sand is seen in it. At the water the tracks are 3 px, and the girl, 9 rows, is about twice as large as she would be there, so that her wave is seen.

Where it departs from them. The turned sand is as wide as the frame and larger than life too. The two tracks lie farther apart than they often do, so that each is read by itself. It is no particular beach, and nothing is written anywhere.

Made here: `track`, a smooth strip with commas in turn left and right along any curve, larger and farther apart toward the viewer, by the sea one pale pixel each; `frame`, whose slats end a pixel short of the stake while it leans; `RINGS`, one ring in four sizes drawn by hand; `run_up`, a thin sheet of water through which the marks still show.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'turtle-tracks'
FRAMES, SPEED = 48, 200
META = {"title": "Somebody Was Here", "category": "nature",
        "description": "Early morning on a wide beach on Zakynthos. One broad track, like a small tractor's, comes up out of the sea to a patch of turned sand and goes back down beside itself. A volunteer sets a little wooden frame round the place. Far down at the water's edge a child waves at the empty sea, waits, and waves again. Then one ring opens on the smooth water, all by itself. "
                       "#greece #zakynthos #beach #sunrise #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_silverforenoon': pk.make_ramp(['#1C4468', '#3A6C94', '#7299B8', '#A9C3D2', '#D6E2E4', '#FAFCF6']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_moon': pk.make_ramp(['#3A3458', '#7A6480', '#C08C7C', '#EEBC7E', '#FCE2A8', '#FFFAE4']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('gr_limewall', 'gr_silverforenoon',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def seg(a, b):
    """The distance of every pixel's middle from the line between two points."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy)


SAND = 'gr_driftsand'
#      each version: horizon, first row of sand, middle of the patch, corners of the way up from the sea and of the way back down to it, the volunteer's ground, the child's column
PLAN = {False: dict(pale=.36, pace=1.45, heap=3.5, sky=30, edge=38, patch=(24, 55), up=((37, 37), (39, 41), (37, 45), (33, 48), (28, 51)), down=((30, 57), (38, 55.6), (46, 52), (50, 46.5), (49, 41.5), (45, 37)), ground=61, child=56, ring=41),
        True: dict(pale=.40, pace=1.60, heap=3.0, sky=16, edge=24, patch=(24, 51), up=((36, 23), (39.5, 29), (39, 35), (35, 41), (28, 47)), down=((30, 53), (39, 51), (47.5, 45), (51.5, 37.5), (49.5, 30), (44, 23)), ground=57, child=56, ring=41)}


def curve(pts, n=400):
    """A smooth line through the points, as n places evenly spaced along it."""
    q = np.array([pts[0], *pts, pts[-1]], float)
    out = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, 60, endpoint=False)[:, None]
        a, b, c, d = q[i - 1:i + 3]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    v = np.vstack([*out, q[-1:]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(v, axis=0).T))]
    e = np.linspace(0, s[-1], n)
    return np.c_[np.interp(e, s, v[:, 0]), np.interp(e, s, v[:, 1])], s[-1]


def track(T, plan, pts):
    """One track: a smooth strip, and on both sides of it commas set in turn left and right, their outer ends lagging behind."""
    line, long = curve(pts)
    way = np.gradient(line, axis=0)
    way /= np.hypot(*way.T)[:, None]
    side = np.c_[-way[:, 1], way[:, 0]]
    near = np.clip((line[:, 1] - plan['edge']) / (plan['patch'][1] - plan['edge']), 0, 1)
    size = (3.0 + 4.6 * near) * np.hypot(side[:, 0], .8 * side[:, 1])
    dry = YY >= plan['edge']
    d = np.hypot(XX[..., None] + .5 - line[:, 0], YY[..., None] + .5 - line[:, 1])
    band = ((d - size * .5).min(-1) <= 0) & dry
    strip = ((d - size * .2).min(-1) <= 0) & dry
    marks, faint = np.zeros((2, N, N), bool)
    at, s = 1.0, 1
    while at < long - .5:
        i = min(int(at / long * len(line)), len(line) - 1)
        r = size[i]
        a = line[i] + side[i] * s * r * .26 + way[i] * .2 * r
        b = line[i] + side[i] * s * r * .54 - way[i] * .2 * r
        if near[i] < plan['pale']:                                                                   # by the sea a mark is one pixel, and pale
            x, y = (line[i] + side[i] * s * r * .5).astype(int)
            faint[max(y, plan['edge']), x] = True
        else:
            marks |= (seg(a, b) <= .52 + .2 * near[i]) & dry
        at += max(1.75, plan['pace'] * (1 + near[i]))
        s = -s
    inside = (XX < plan['patch'][0] + 9) & (YY > plan['ground'] - 12)                       # within the frame lies the turned sand
    marks &= ~inside
    T.lift(band & ~strip & ~marks & ~faint, -.4 * np.clip((YY - plan['edge']) / 8, 0, 1))
    T.lift(strip & ~marks, .8)
    T.lift(marks, -1.9)
    T.lift(faint, -1.0)
    T.lift(np.roll(marks, 1, 0) & ~marks & ~strip & (YY > plan['edge'] + 6), 1.2)


#      the turned sand, a low heap: long lumps, light on top, with broken shade below
HEAP = ['....lll.......', '..llmmmmll....', '.lmmmmmddmll..', '.mmmdd.mmmmmd.', 'mlllmmmdmmmdd.', 'mmmmmlllldmmmm', 'mmddmmmmmmddm.', '.ddd..mm.ddd..']


#      round it a small fence: four stakes, near ones 5 rows and far ones 4, and four slats a third below their tops. The near left stake is the last to be set and leans when nobody holds it
WOOD = {'w': ('gr_haywood', 9.4), 'v': ('gr_haywood', 8.4), 'V': ('gr_haywood', 7.8)}
STAKE = {0: (0, 0, 0, 0, 0), 1: (1, 1, 0, 0, 0), 2: (2, 1, 1, 0, 0)}                  # columns out to the left, from its top down


def frame(T, plan, lean, front):
    """The far slat, its stakes and the slats at the sides, or the near slat and its stakes. While the last stake leans, the slats end one pixel short of it."""
    y, l, r = plan['ground'], plan['patch'][0] - 8, plan['patch'][0] + 9
    far, dx, rn, rf = y - 8, 3, y - 2, y - 10                                              # the far stakes' foot and how far in they stand, the near and the far slat's row
    if not front:
        T.put((YY == rf) & (XX > l + dx) & (XX < r - dx), *WOOD['v'])
        for c in (l + dx, r - dx):
            T.put((XX == c) & (YY >= far - 3) & (YY <= far), *WOOD['w'])
        return
    for j in range(rf + 2, rn):
        t = (j - rf) / (rn - rf)
        if not (lean and j == rn - 1):
            T.dot(l + dx - np.ceil(dx * t - .5), j, *WOOD['V'])
        T.dot(r - dx + np.ceil(dx * t - .5), j, *WOOD['V'])
    T.put((XX > l) & (XX < r) & (YY == rn), *WOOD['v'])
    for j in range(5):
        T.dot(l - STAKE[lean][j], y - 4 + j, *WOOD['w'])
        T.dot(r, y - 4 + j, *WOOD['w'])


def patch(T, plan):
    x, y = plan['patch'][0] - 6, plan['ground'] - 8
    for j, row in enumerate(HEAP):
        for i, ch in enumerate(row):
            if ch != '.':
                T.step[y + j, x + i] = plan['heap'] + {'l': 1.7, 'm': 0, 'd': -1.1}[ch]


#      the volunteer in profile, facing right, on his knees, his feet at the left; the stake is in the column after the last. Upright, bent forward from the hips, and with a shoulder raised
UP = ['....hhhh......', '...hhhss......', '.jjhhses......', '.j.hhsssn.....', '....hsss......', '.....ss.......', '...utttt......', '...uttttt.....', '...utttt......', '...uttto......', '..ooooooooo...', '.oooookkkkk...', 'ddkkkkkkk.....']
BENT = ['.......hhhh...', '......hhhss...', '....jjhhses...', '....j.hhsssn..', '.......hsss...', '.......sss....', '....uttttt....', '...uttttt.....', '..uttttt......', '..utttt.......', '..ooooooo.....', '.oooooookkk...', 'ddkkkkkkkk....']
WAVE = [r[1:] + '.' for r in UP[:5]] + ['....sss.......', '...uttttt.....'] + UP[7:]
#      his arms, near and far: column and row, sleeve (3), forearm (4), hand (2), each pixel beside the last
HOLD = ((7, 6), (8, 6), (8, 7), (9, 7), (10, 7), (11, 7), (12, 7), (13, 7), (13, 8))
LOW = ((6, 8), (7, 8), (8, 8), (8, 9), (9, 9), (10, 9), (11, 9), (12, 9), (13, 9))
MAN = {'hold': (BENT, HOLD, LOW),
       'reach': (BENT[:8] + ['..uttttt......', '..uttttt......'] + BENT[10:], ((6, 6), (7, 6), (7, 7), (8, 7), (9, 7), (9, 8), (10, 8), (11, 8), (11, 9)), None),
       'look': (UP, HOLD, None),
       'wave': (WAVE, ((7, 6), (8, 6), (9, 6), (9, 5), (9, 4), (10, 4), (10, 3), (10, 2), (11, 2)), None),
       'wave out': (WAVE, ((8, 6), (9, 6), (10, 6), (10, 5), (11, 5), (11, 4), (12, 4), (12, 3), (13, 3)), None)}
SKIN = 'gr_skincoffee'
HIS = {'h': ('gr_hair', .6), 'j': ('gr_hair', .6), 's': (SKIN, 4.7), 'n': (SKIN, 4.7), 'e': (SKIN, .8), 't': ('gr_cloth_teal', 5.0), 'u': ('gr_cloth_teal', 4.0), 'o': ('gr_denim', 3.6), 'k': (SKIN, 4.7), 'd': ('gr_hair', 2.0),
       'F': ('gr_cloth_teal', 4.0), 'f': (SKIN, 4.0), 'G': (SKIN, 4.6)}


def volunteer(T, plan, how):
    rows, near, far = MAN[how]
    x, foot = plan['patch'][0] - 22, plan['ground'] + 1
    top = foot - len(rows) + 1
    T.lift((YY == foot + 1) & (XX >= x) & (XX <= x + 11), -1.2)
    if far:
        for n, (i, j) in enumerate(far):
            T.dot(x + i, top + j, *HIS['F' if n < 3 else 'f' if n < 7 else 'G'])
    T.sprite(rows, x, foot, HIS)
    for n, (i, j) in enumerate(near):
        T.dot(x + i, top + j, *((('gr_cloth_teal', 6.4), (SKIN, 5.0), (SKIN, 5.6))[(n > 2) + (n > 6)]))


#      the child, in profile toward the sea on the left; arms: sleeve (1), forearm (3), hand (1)
GIRL = ['.yyy.', '.syyy', '.ssyy', '.www.', '.wwx.', '.wwx.', '.ccc.', '.l.l.', '.l.l.']
LEAP = [*GIRL[:7], '.l.l.', '..l.l']                                                  # in the air: knees forward, heels behind, each leg as long as when she stands
ARMS = {'rest': (((0, 3), (-1, 3), (-1, 4), (-1, 5), (0, 5)),),
        'high': (((0, 3), (-1, 3), (-1, 2), (-1, 1), (-1, 0)),),
        'wide': (((0, 3), (-1, 3), (-2, 3), (-2, 2), (-2, 1)),),
        'seek': (((0, 3), (-1, 3), (-1, 2), (-1, 1), (0, 1)),),
        'both': (((0, 3), (-1, 3), (-1, 2), (-1, 1), (-1, 0)), ((4, 3), (5, 3), (6, 3), (6, 2), (6, 1))),
        'open': (((0, 3), (-1, 3), (-2, 3), (-2, 2), (-2, 1)), ((4, 3), (5, 3), (6, 3), (6, 2), (6, 1)))}
HERS = {'y': ('gr_straw', 7.0), 's': ('gr_skinlight', 6.0), 'w': ('gr_limewall', 8.0), 'x': ('gr_limewall', 6.0), 'c': ('gr_coral', 5.0), 'l': ('gr_skinlight', 5.0)}


def child(T, plan, how, up):
    x, foot = plan['child'] - 2, plan['edge'] + 1
    T.lift((YY == foot + 1 - (up > 0)) & (XX >= x + up) & (XX <= x + 4), -.9)
    T.sprite(LEAP if up else GIRL, x, foot - up, HERS)
    for arm in ARMS[how]:
        for n, (i, j) in enumerate(arm):
            T.dot(x + i, foot - up - 8 + j, *(HERS['x'] if n == 0 else ('gr_skinlight', 5.4) if n < 4 else ('gr_skinlight', 6.4)))


#      the story, pose by pose (32 poses)
HE = {0: 'reach', 2: 'hold', 8: 'look', 14: 'hold', 18: 'look', 22: 'wave out', 24: 'wave', 26: 'wave out', 28: 'wave', 29: 'reach'}
LEAN = {0: 2, 1: 1, 2: 0, 26: 1, 28: 2}
SHE = {0: 'rest', 2: 'high', 3: 'wide', 5: 'high', 7: 'wide', 9: 'rest', 10: 'seek', 14: 'both', 16: 'open', 18: 'both', 20: 'rest', 21: 'both', 23: 'open', 25: 'both', 26: 'open', 28: 'high', 30: 'rest'}
JUMP = {0: 0, 21: 2, 22: 0, 23: 2, 24: 0}
RING = {0: (), 19: ((0, 1.9),), 21: ((1, 1.8),), 23: ((2, 1.6),), 25: ((3, 1.3), (1, 1.0)), 27: ((3, .7), (2, .5)), 28: ()}
#      half of each ring from its middle row upward; the lower half is the same. Nothing is in its middle
RINGS = [['#...#', '.###.'], ['##.....##', '..#####..'], ['#...........#', '.##.......##.', '...#######...'], ['#...............#', '.#.............#.', '..##.........##..', '....#########....']]


#      a small wave after the ring: how many rows it runs up the sand, and how wet the sand is that it leaves
RUN = {0: 0, 26: 1, 27: 2, 28: 3, 29: 2, 30: 1, 31: 0}
WET = {0: .5, 1: .3, 3: .15, 5: 0, 28: .7}
GLINTS = ((4, 2, 7), (13, 5, 5), (21, 3, 6), (31, 6, 5), (47, 1, 5), (8, 6, 4), (26, 1, 4), (60, 4, 4))


def sea(T, p, plan):
    h, e = plan['sky'], plan['edge']
    on = (YY >= h) & (YY < e)
    T.put(on, 'gr_silverforenoon', np.interp(YY, (h, e), (3.4, 5.0)))
    T.put(YY == e - 1, 'gr_silverforenoon', 6.2)
    for i, (x, y, w) in enumerate(GLINTS):                                              # each a little to the right and back, twice as slow as a wave
        d = (0, 1, 2, 1)[(p // 8 + i) % 4]
        T.lift((YY == h + y) & (XX >= x + d) & (XX < x + d + w), .8)
    for n, up in at_pose(RING, p):
        for j, row in enumerate(RINGS[n]):
            for i, ch in enumerate(row):
                if ch == '#':
                    for k in {j, -j}:
                        T.step[h + 3 + k, plan['ring'] - len(row) // 2 + i] += up


def run_up(T, p, plan):
    """The wave's thin sheet lies over the lowest marks, which show through it; it drains, the sand shines a while, and the marks are there again."""
    e = plan['edge']
    bow = 1 - ((XX + .5 - 41) / 21) ** 2
    T.lift((YY >= e) & (YY < e + 3.4 * bow), -at_pose(WET, p))
    top = e + np.round(at_pose(RUN, p) * bow)
    on = (YY >= e) & (YY < top)
    T.put(on, 'gr_silverforenoon', 5.2 + (T.step - 3) * .45)
    T.put(on & (YY == top - 1), 'gr_silverforenoon', 7.0)


def place(T, p, art):
    plan = PLAN[art]
    h, e = plan['sky'], plan['edge']
    glow = np.clip((XX - 14) / 50, 0, 1) * np.clip((YY - h + 5) / 5, 0, 1)
    if art:
        T.put(YY < h, 'gr_moon', np.interp(YY, (0, 6, 12, h), (.2, .9, 2.0, 4.2)) + .9 * glow)
    else:
        T.put(YY < h, 'gr_moon', np.interp(YY, (0, 12, 25, h), (0, .2, .6, 4.2)) + 1.2 * glow)
    hill = h - np.round(np.interp(XX, (0, 5, 11, 17, 25, 31), (3, 2.6, 3.4, 2, 1.2, 0)))
    T.put((YY >= hill) & (YY < h), 'gr_silverforenoon', 1.6)
    T.lift((YY == hill) & (YY < h), .5)
    sea(T, p, plan)
    T.put(YY >= e, SAND, np.interp(YY, (e, e + 2, 63), (2.2, 3.2, 4.4) if not art else (1.68, 2.66, 3.84)) + .7 * np.clip((XX - 10) / 54, 0, 1))
    T.lift((YY > e + 3) & (vn(XX, YY * 3.6, 12, 8) > .68), .4)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    plan = PLAN[art]
    place(T, p, art)
    track(T, plan, plan['up'])
    track(T, plan, plan['down'])
    run_up(T, p, plan)
    patch(T, plan)
    frame(T, plan, at_pose(LEAN, p), False)
    child(T, plan, at_pose(SHE, p), at_pose(JUMP, p))
    frame(T, plan, at_pose(LEAN, p), True)
    volunteer(T, plan, at_pose(HE, p))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'somebody was here')


if __name__ == '__main__':
    skies = {'the sky before sunrise': [(y, pk.shade('gr_moon', s)) for y, s in ((0, 0), (12, .2), (25, .6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
