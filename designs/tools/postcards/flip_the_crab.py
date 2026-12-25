"""flip-the-crab: a girl turns a horseshoe crab right side up, it walks off to the sea without a word, and farther along the beach lies the next one; one of the Delaware series, for 30 May 2028, on a 64x64 LED panel.

The picture. A wide wet beach by Delaware Bay on a soft grey morning. The eye looks along the beach: low dunes far off at the left, the water at the right, and a line of thin foam between that runs to the horizon. At the left a girl of eight, black braids with coral ties, dark brown skin, a sky-blue rain jacket, dark trousers and yellow boots. In front of her a horseshoe crab, large and near, and beyond it two more, small with distance, each on its back.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She has come upon a crab that lies on its back, its hollow dark and its legs folding slowly, one after the other, toward the middle, while the tail presses down as a lever and lifts again. She crouches, looks, lays both hands on the rim of its shell and lifts the front; it goes up on its edge between her hands, the tail pointing away from her, and over. She keeps hold until it is lower than her wrists, sets it down with its head to the sea and only then opens her hands. It sits a moment. Then it walks off, its shell swaying by a pixel, the tail going up and down, and its track grows behind it: a line of dots at each side and the line of the tail between them. She waves. No answer. A low wave comes to meet it, the shell goes under rim first and is a shade in the water and then nothing, and the wave runs on up to her boots and wipes the track away. She lifts her head and looks along the beach. There lies the next one.

How the loop closes. She walks on, and the beach comes toward her: the crab that lay small in the distance grows with every step until it lies in front of her as the first one did, and the one behind it has taken its place. The sand, the pools and the bends of the water's edge repeat after exactly the distance from one crab to the next.

The face. The light text pair stands on plain grey-blue cloud that only turns pale below the date. The horizon lies eight rows lower than in the art version; the girl, the crab and all that they do are the same in both, whole and below row 28, and nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. Maryland Department of Natural Resources: turn a horseshoe crab over gently, pick it up by its sides with two hands and never by the tail; it does not bite or strike; it steers with the tail and rights itself with it; six pairs of limbs, the first small ones at the mouth, the last ones the pushers; five pairs of gills behind them; two large eyes at the sides among ten. WHYY, a public radio station, with the advice of the Center for the Inland Bays in Delaware: hold it by the edge of the shell, have the tail straight before it is set down, and it is quite safe to handle. Delaware Public Media: a board at the beach of Kitts Hummock asks readers to turn over crabs that lie on their backs. Delaware Department of Natural Resources and Environmental Control: they spawn on the bay beaches in May and June, mostly around the new and the full moon; males are smaller than females; taking them needs a permit. United States Fish and Wildlife Service: a large female is 60 cm long with her tail and 30 cm wide, males a quarter or more smaller; dull olive green or brown. Georgia Life Traces: the track is as wide as the body, with the drag marks of the tail inside it.

Sizes. The girl stands 21 rows high, and at about 1.27 m that is about 17 px to the metre. A crab of 60 cm would be 10 px long; it is drawn 26 long with its tail and 13 high, two and a half times life size, because the picture is about how it is held, turned and walks.

Where it departs from them. A child would have to kneel down to it, and it would be heavier work. It walks off far faster than any crab does; no source that was read gives a speed. The large eyes sit farther forward and are higher bumps than the two dark pixels here. Most turned crabs lie at the line of the last tide, nearer to one another and less neatly.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flip-the-crab'
FRAMES, SPEED = 48, 200
META = {"title": "Right Side Up", "category": "nature",
        "description": "A soft grey morning on a wide wet beach by Delaware Bay. A girl in a sky-blue rain jacket finds a horseshoe crab lying on its back, takes it gently by the sides of its shell and turns it over. It sits for a moment. Then it walks off to the sea without a word, its track behind it, and she waves anyway. She looks along the beach. There lies the next one. "
                       "#delaware #horseshoecrab #beach #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_baysilver': pk.make_ramp(['#2C3C54', '#5E7690', '#94AAB6', '#C6D0CE', '#EEE4D0', '#FFF8E6']),
    'dl_biscuit': pk.make_ramp(['#3C3440', '#6E5C5C', '#A08874', '#CEB08C', '#EED6AC', '#FFF6DE']),
    'dl_darkshell': pk.make_ramp(['#14110F', '#342A20', '#5C4A34', '#8C7654', '#C2B08C', '#F0EAD6']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
})
# drawn in quarter steps
FINE = ('dl_baysilver', 'dl_rainlight',)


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


# ---- the horseshoe crab, drawn by hand: about 2.4 times life size beside the child
SHELL = 'dl_darkshell'
CRAB = {'o': (SHELL, 1.2), 'd': (SHELL, 2.0), 'm': (SHELL, 3.0), 'n': (SHELL, 3.8), 'H': (SHELL, 6.0), 'W': (SHELL, 8.4), 'e': (SHELL, .2), 't': (SHELL, 1.4), 'z': (SHELL, 1.6),
        'a': (SHELL, 2.8), 'b': (SHELL, 4.2), 'g': (SHELL, 5.0), 'G': (SHELL, 2.8), 'v': (SHELL, 2.1), 'l': (SHELL, 6.4), 'c': (SHELL, 5.6), 's': ('dl_biscuit', 2.4)}
DOME = ['..............oooooo......',
        '...........ooommmmmmoo....',
        '..........odmennnHHnmmo...',
        '.........oomnnnHWWHnnmmo..',
        '........z..omnnnHHnnnnmmo.',
        '.......zaabodnnnnnnnnnnmo.',
        '.......aaaabodmmmmnnnnnmmo',
        '.......abbbbodnnnnmmmmnmmo',
        '.......zaaabodnnnnnnnnnmmo',
        '........z..omnnnnnnnmmmdo.',
        '.........oodmemmmmmmmddo..',
        '..........oodddddddddoo...',
        '............ooooooooo.....']
#        the same shell turned over, its hollow toward us: the outline of DOME the other way round, dark inside
BOWL = ['......oooooo.......',
        '....oommmmmmooo....',
        '...omvvvvvvvvmoo...',
        '..omvvvvvvvvvvmoo..',
        '.omvvvvvvvvvvvo..z.',
        '.omvvvvvvvvvvvogGgz',
        'omvvvvccccvvvvogGgG',
        'omvvvvvvvvvvvvogGgG',
        'omvvvvvvvvvvvvogGgz',
        '.omvvvvvvvvvvvo..z.',
        '..ommvvvvvvvvmoo...',
        '...oommmmmmmmmoo...',
        '.....ooooooooo.....']
#        its legs, four a side, from the rim to the middle: stretched and folded
LEGS = (((3, 3), (3, 4), (4, 5)), ((3, 3), (4, 4), (5, 4))), (((6, 2), (6, 3), (7, 4)), ((6, 2), (7, 3), (7, 4))), (((9, 2), (10, 3), (9, 4)), ((9, 2), (9, 3), (9, 4))), (((12, 3), (13, 4), (12, 5)), ((12, 3), (12, 4), (11, 5))), \
       (((4, 9), (3, 8), (4, 7)), ((4, 9), (4, 8), (5, 7))), (((6, 10), (7, 9), (7, 8)), ((7, 10), (7, 9), (8, 8))), (((9, 10), (10, 9), (10, 8)), ((10, 10), (10, 9), (10, 8))), (((13, 11), (13, 10), (13, 9), (12, 8)), ((12, 10), (13, 9), (13, 8), (12, 7)))
TIP = ['.....oo.................',
       '...oommvl...............',
       '..odmvvvvo..............',
       '..odmvllvvl.............',
       '..odmvvvlvvo............',
       '..oddmvvvvlvl...........',
       '...odmvllvvvo...........',
       '....odmvvlvvvo..........',
       '.....oddmvvlvoz.........',
       '.......oooovogaz........',
       '...........zaGgaa.......',
       '.............zaadtttt...',
       '...............z....tttt']
EDGE = ['....oo........',
        '..oommo.......',
        '.odmnvo.......',
        '.dmnmvll......',
        'odmnmvo.......',
        'odHnmvll......',
        'odHnmvo.......',
        'odHnmvll......',
        'odmnmvo.......',
        '.dmnmvll......',
        '.odmmvo.......',
        '..ooooo.......',
        '...daGgo......',
        '....zdaGtt....',
        '.....z...tttt.']
OVER = ['..............oooo..',
        '...........oommmmmo.',
        '.........oomnnnnmmo.',
        '.......oomnHHnnnmvl.',
        '......odmnHWHnnmvo..',
        '.....odmnnHnnnmvl...',
        '....odemnnnnnmvo....',
        '....oodmnnnmmvl.....',
        '..zaabodmmmmvo......',
        '.zaabbbooooooo......',
        '..aaabbaaz..........',
        '...zaaaaz...........',
        '.....z..............']


def crab(T, how, x, y, tail=0, legs=0, folded=False):
    """The crab. On its back or on its feet: its middle row on row y, the left end of its shell at column x; the hand-drawn views in between: their left column and lowest row.
    tail: rows its tip is raised; legs: pose of the ten legs; folded: they are drawn in."""
    if how in ('lift', 'slope'):                                       # one end higher than the other by up to `tail` rows: the flat view with its columns pushed up
        F = Tones()
        crab(F, 'back' if how == 'lift' else 'dome', x, y, 0, 0, how == 'lift' or None)
        for c in range(N):
            up = int(round(np.clip((tail - .4) * (1 - (c - x) / 22 if how == 'lift' else (c - x + 4) / 22), 0, tail)))
            for q in np.nonzero(F.step[:, c] >= 0)[0]:
                if q - up >= 0:
                    T.dot(c, q - up, F.names[F.name[q, c]], F.step[q, c])
    elif how == 'back':
        T.sprite(BOWL, x, y + 5, CRAB)
        for i, leg in enumerate(LEGS):                                 # one after the other, left and right not alike
            for c, row in leg[folded or (legs + i + i // 4) % 4 > 1]:
                T.dot(x + c, y - 7 + row, SHELL, 6.6)
        for i in range(7):
            T.dot(x + 19 + i, y - round(tail * i / 6), SHELL, 1.4)
    elif how == 'dome':
        T.sprite(DOME, x - 7, y + 5, CRAB)
        for i in range(7 if folded is False else 2):                   # hardly any of the tail is seen while it stands on its hind end
            T.dot(x - 1 - i, y - round(tail * i / 6), SHELL, 1.4)
        for i, c in enumerate((9, 11, 13, 15)):
            if (i + legs) % 2 and legs:
                T.dot(x + c - 4, y + 6, SHELL, 1.6)
    else:
        T.sprite({'tip': TIP, 'edge': EDGE, 'over': OVER}[how], x, y, CRAB)


# ---- the girl, eight years old, 21 rows. All looking right; column 0 is her heel, row 0 her soles
SKIN = 'dl_skincoffee'
GIRL = {'h': ('dl_hair', .7), 'H': ('dl_hair', 1.9), 's': (SKIN, 5.0), 'S': (SKIN, 5.6), 'm': (SKIN, 3.8), 'e': ('dl_hair', 0), 'i': ('dl_coral', 5.2),
        'J': ('dl_shirtblue', 5.2), 'j': ('dl_shirtblue', 4.0), 'l': ('dl_shirtblue', 6.2), 'c': ('dl_shirtblue', 8.4), 'o': ('dl_shirtblue', 3.4),
        'p': ('dl_denim', 1.4), 'q': ('dl_denim', .6), 'y': ('dl_cloth_yellow', 5.8), 'Y': ('dl_cloth_yellow', 6.6), 'w': ('dl_cloth_yellow', 4.4)}
HEAD = {'level': ['..hhhh...',
                  '.hhHHhh..',
                  '.hhhhsss.',
                  '.hhhsses.',
                  '.hhsssssS',
                  '..hsssss.',
                  '...ssmms.',
                  '...ssss..',
                  '...mm....'],
        'look': ['..hhhh...',
                 '.hhHHhh..',
                 '.hhhhsss.',
                 '.hhhsses.',
                 '.hhsssssS',
                 '..hsssss.',
                 '...ssmms.',
                 '...ssss..',
                 '...ss....',
                 '...ss....'],
        'gaze': ['...hhhh..',
                 '..hhHhhh.',
                 '.hhhhhhh.',
                 '.hhhhsss.',
                 '.hhhsses.',
                 '..hsssssS',
                 '..hssmm..',
                 '...ssss..',
                 '...mm....'],
        'down': ['...hhhh..',
                 '..hhHhhh.',
                 '.hhhhhhh.',
                 '.hhhhsss.',
                 '.hhhsses.',
                 '..hsssssS',
                 '..hssss..',
                 '...ssmm..',
                 '...ssss..']}
BODY = {'stand': ['.oJJJ..',
                  'ojJJJJ.',
                  'ojJJJJ.',
                  '.jJJJJ.',
                  '.jJJJJJ',
                  'jJJJJJJ',
                  'jjjJJJJ',
                  '..pppp.',
                  '..pppp.',
                  '..qppp.',
                  '..wyYy.',
                  '..wyYy.',
                  '..wyyyy'],
        'step': ['.oJJJ....',
                 'ojJJJJ...',
                 'ojJJJJ...',
                 '.jJJJJ...',
                 '.jJJJJ...',
                 '.jJJJJJ..',
                 '.jjJJJJ..',
                 '..pppp...',
                 '..qpppp..',
                 '.qqq.ppp.',
                 '.ww...yY.',
                 'www...yYy',
                 'w.....yyy'],
        'crouch': ['.......oJJJ....',
                   '.....ojJJJJJ...',
                   '....jJJJJJJJ...',
                   '...jJJJJJJjppp.',
                   '..jJJJJJJjppppp',
                   '..jJJJJJjppppp.',
                   '..jjJJJjppqpp..',
                   '...jjjjpppqyYy.',
                   '....qqqpp.wyYy.',
                   '...www....wyYy.',
                   '...wwww...wyyyy'],
        'reach': ['.........oJJJ...',
                  '......ojJJJJJJ..',
                  '....jJJJJJJJJJ..',
                  '..jJJJJJJJJjj...',
                  '..jJJJJJJjpppp..',
                  '..jjJJJjpppppp..',
                  '...jjjppppqpp...',
                  '....qqpp.wyYy...',
                  '...www...wyYy...',
                  '...wwww..wyyyy..'],
        'bend': ['.........oJJJ..',
                 '.......ojJJJJJ.',
                 '......jJJJJJJJ.',
                 '....jJJJJJJJj..',
                 '...jJJJJJJjj...',
                 '...jJJJJJj.....',
                 '...jjJJJjpp....',
                 '....jppppppp...',
                 '....qqpppppp...',
                 '....qqq.qppp...',
                 '....wwy..yYy...',
                 '....www..yYy...',
                 '....wwww.yyyy..']}
#        pose: body, column of its first column, head, its column and row (over the soles), the shoulder
POSE = {'stand': ('stand', 0, 'level', 0, 13, (3.0, -11.0)),
        'wave': ('stand', 0, 'level', -1, 13, (4.5, -12.5)),
        'proud': ('stand', 0, 'level', -1, 13, (3.0, -11.0)),
        'gaze': ('stand', 0, 'gaze', 0, 13, (3.0, -11.0)),
        'look': ('stand', 0, 'look', 0, 13, (3.0, -11.0)),
        'step': ('step', -1, 'level', 0, 13, (3.0, -11.0)),
        'crouch': ('crouch', -3, 'down', 5, 11, (6.4, -9.0)),
        'reach': ('reach', -3, 'down', 7, 10, (8.5, -7.6)),
        'bend': ('bend', -4, 'down', 6, 13, (7.4, -11.0))}
BONE = 4.2


def limb(T, s, h, far=False, up=False):
    """An arm: shoulder s, hand h, two bones of one length, the elbow below or behind. up: an open hand, one finger standing out."""
    (sx, sy), (hx, hy) = s, h
    d = np.hypot(hx - sx, hy - sy)
    if d > 2 * BONE + .01:
        raise ValueError(f'hand out of reach: {d:.2f}')
    k = np.sqrt(max(0, BONE ** 2 - d * d / 4)) / max(d, .01)
    mx, my, nx, ny = (sx + hx) / 2, (sy + hy) / 2, -(hy - sy) * k, (hx - sx) * k
    e = (mx + nx, my + ny)
    tone = ('dl_shirtblue', 3.6 if far else 6.0)
    path = [(sx + (e[0] - sx) * t, sy + (e[1] - sy) * t) for t in np.linspace(0, 1, 9)] + [(e[0] + (hx - e[0]) * t, e[1] + (hy - e[1]) * t) for t in np.linspace(0, .72, 8)]
    for a, b in path:
        for i in (0, 1):
            T.dot(np.floor(a) + i, np.floor(b), *tone)
            if not far:
                T.dot(np.floor(a) + i, np.floor(b) + 1, tone[0], 5.4)
    x, y = np.floor(hx), np.floor(hy)
    a, b = path[-1]
    for i in (0, 1):
        T.dot(np.floor(a) + i, np.floor(b), 'dl_shirtblue', 7.2 if far else 8.6)
    for i in (0, 1):
        for j in (0, 1)[:2 - up]:
            T.dot(x + i, y + j, SKIN, 5.2 if far else 5.8)
    if up:
        T.dot(x + 1, y - 1, SKIN, 5.8)
    return e


def girl(T, pose, x, foot, near):
    body, bx, face, hx, up, s = POSE[pose]
    at = lambda h: (x + h[0], foot + h[1])
    T.sprite(BODY[body], x + bx, foot, GIRL)
    T.sprite(HEAD[face], x + hx, foot - up + 1, GIRL)
    nx, ny = x + hx + 1, foot - up + 6 - len(HEAD[face])                       # the two braids hang straight down from behind the ears, each with its tie
    for dx, n in ((-1, 4), (1, 5)):
        for i in range(n):
            T.dot(nx + dx, ny + i, 'dl_hair', .7 if i % 2 else 1.5)
        T.dot(nx + dx, ny + n, 'dl_coral', 5.2)
    limb(T, at(s), at(near), up=pose == 'wave')


# ---- the beach. The eye walks along it with the child: everything on the ground lies at a distance ahead (0 beside her, 1 at the next crab) and runs toward one point on the horizon
HORIZON = {False: 29, True: 21}
VP = 46.0                                                              # its column
LANE = 51                                                              # the row of the ground beside her
AHEAD = 1.8


def shrink(d):
    """How large a thing is that lies d ahead."""
    return 1 / (1 + AHEAD * d)


#        how far the walk to the next one has come
CAM = {0: 0, 27: .12, 28: .34, 29: .62, 30: .82, 31: .93}


def plan(art):
    """Of each pixel of the ground: its size, how far ahead it lies, and how far to the side in pixels of her own distance."""
    h = HORIZON[art]
    s = np.maximum(YY - h + .5, .5) / (LANE - h)
    return s, (1 / s - 1) / AHEAD, (XX - VP) / s


SKY = {False: ((0, 0), (12, .2), (25, .2), (26, 1.0), (27, 2.2), (28, 3.4), (29, 4.4)), True: ((0, .8), (7, 1.4), (14, 2.4), (18, 3.5), (21, 5.0))}


def sky(T, p, art):
    h = HORIZON[art]
    T.put(YY < h, 'dl_baysilver', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:
        for y, x0, x1, by in ((3, 6, 40, .6), (4, 0, 47, .6), (5, 14, 58, .4), (9, 30, 63, .6), (10, 22, 63, .5), (11, 38, 57, .4), (14, 0, 25, .5), (15, 4, 33, .4)):
            T.lift((YY == y) & (XX >= x0) & (XX <= x1), by)


#        the water's edge beside the crab's way: columns it has run up the sand
RUN = {0: 0, 17: 2, 18: 5, 19: 10, 20: 17, 21: 25, 22: 34, 23: 41, 24: 42, 25: 35, 26: 23, 27: 12, 28: 4, 29: 0}
SHORE = 10.0


def shore(p, art):
    """How many columns (of her own distance) each pixel lies seaward of the water's edge."""
    s, d, u = plan(art)
    w = d + at_pose(CAM, p)
    run = at_pose(RUN, p) * np.exp(-(np.minimum(d, 0) / .5) ** 2 - (np.maximum(d, 0) / .55) ** 2)
    return u - SHORE - 1.6 * np.sin(2 * np.pi * w) + run


def loop_noise(u, w, rows, seed):
    """Noise on the ground that comes back after one crab's distance, so that the walk ends on the sand it began on."""
    f = w % 1
    k = np.clip((f - .8) / .2, 0, 1)
    return vn(u, f * rows, 1.0, seed) * (1 - k) + vn(u, (f - 1) * rows, 1.0, seed) * k


def beach(T, p, art):
    h = HORIZON[art]
    s, d, u = plan(art)
    w = d + at_pose(CAM, p)
    on = YY >= h
    grain = np.where(s > .25, loop_noise(u / 9.0, w, 26, 5), .5)
    T.put(on, 'dl_biscuit', whole(np.interp(u, (-60, -30, -10, 10), (4.6, 4.2, 3.8, 3.5)) + .5 * (grain > .62) - .5 * (grain < .3), 2))
    # the last ebb still stands in long flat sheets and mirrors the cloud
    pool = loop_noise(u / 13.0, w, 9, 12)
    for size, x, y in ahead(p, art):                                   # none of them close to a crab, which would lose its outline
        pool = np.where((np.abs(XX - x) < size / 2 + 3) & (np.abs(YY - y + size / 4) < size / 4 + 3), 0, pool)
    T.put(on & (pool > .62 + 2 * np.maximum(np.abs(w % 1 - .5) - .2, 0)) & (u > -34) & (s > .16), 'dl_baysilver', whole(3.7 + .5 * (pool > .78), 4))
    sea = shore(p, art)
    wet = on & (sea > 0)
    T.put(wet, 'dl_baysilver', whole(np.interp(YY, (h, h + 4, LANE, 63), (5.0, 4.4, 3.7, 3.5)) + .5 * (vn(XX / 7.0, YY, 1.0, 30 + p // 4) > .68), 4))
    T.put(on & (np.abs(sea - .6 / s * .8) < .8 / s) & (s > .1), 'dl_baysilver', 5.6)
    # low dunes, too far off to move
    ridge = h - 1 - 2.4 * np.clip(1 - XX / 34, 0, 1) - .9 * vn(XX / 5.0, 0 * XX, 1.0, 3) * (XX < 36)
    T.put((YY >= ridge) & (YY < h + 1) & (XX < 38), 'dl_rainlight', whole(2.2 + .8 * (vn(XX / 2.0, YY, 1.0, 9) > .55), 2))
    T.put((YY == h + 1) & (XX < 36), 'dl_biscuit', 5.4)


# ---- the crab's story, pose by pose: how it lies, the column of its shell, the row of its middle, tail, legs
FIND, START = 17, 23                                                   # where it is found, and where it stands when it has been turned
CRABS = {0: ('back', FIND, 47, 2), 1: ('back', FIND, 47, 0), 2: ('back', FIND, 47, -2), 3: ('lift', 17, 47, 1), 4: ('lift', 18, 47, 5), 5: ('tip', 16, 52, 0), 6: ('edge', 17, 52, 0), 7: ('edge', 19, 52, 0), 8: ('over', 14, 52, 0), 9: ('slope', 19, 47, 3), 10: ('dome', START, 47, 1), 13: ('dome', START, 47, 0)}
FIRST = 14                                                             # the pose in which it sets off


def walked(p):
    return START + round(3.15 * max(0, p - FIRST + 1))


def track(T, p, art):
    """Two lines of dots from the tips of the legs, and between them the line of the tail, until the water has been over them."""
    if FIRST <= p < 23:
        dry = np.max([shore(q, art) for q in range(FIRST, p + 1)], axis=0) < 0
        for x in range(START - 1, min(walked(p) + 6, N)):
            for y, on, step in ((48, x < walked(p) - 5 and x % 9 < 7, 2.2), (43, x > START + 7 and x % 4 == 0 and x < walked(p) + 2, 1.8), (52, x % 4 == 2 and x < walked(p) + 2, 1.8)):
                if on and dry[y, x]:
                    T.dot(x, y, 'dl_biscuit', step)


#        the next ones along the beach, by length: too far off for an outline, a dark bowl with a lighter middle
FAR = {7: ['.mmm...', 'mmcmdtt', '.mm....', '..s....'],
       10: ['.mmmmm....', 'mmcccmmd..', 'mmmccmmdtt', '.mmmm.....', '..sss.....'],
       12: ['..ooooo.....', '.ovlvvlo....', 'ovvvccvvog..', 'ovlvvlvvogtt', '.ooooooo....', '...sss......'],
       14: ['...ooooo......', '.oovlvvloo....', 'ovlvvlvvvog...', 'ovvvcccvvogttt', 'ovvlvvvlvog...', '.oolvvlvoo....', '...ooooo......'],
       18: ['....ooooo.........', '..oolvvlvoo.......', '.ovvlvvvlvlo......', 'ovlvvlvvvvvvog....', 'ovvvvvcccvvvogtttt', 'ovvvlvvvlvvvog....', '.ovlvvlvvvlo......', '..oovvlvvoo.......', '....ooooo.........'],
       22: ['.....oooooo...........', '...oommmmmmoo.........', '..omlvvlvvlvmo........', '.omvlvvlvvlvvlo.......', '.omvvlvvvvvvvlvog.....', 'omvvvvvccccvvvvogGtttt', 'omvvvvvvvvvvvvvogGg...', '.omvlvvvlvvvlvvog.....', '.omvlvvlvvvlvvlo......', '..omvvvlvvvlvmo.......', '...ooommmmmooo........', '.....oooooo...........']}


def ahead(p, art):
    """The ones still to be turned over, far to near: size, column and lowest row."""
    h = HORIZON[art]
    for k in (3, 2, 1):
        d = k - at_pose(CAM, p)
        s = shrink(d)
        if s >= .21:
            yield min(FAR, key=lambda n: abs(n - 26 * s)), VP + (FIND + 12 - VP) * s - 14 * np.clip((d - 1) / .3, 0, 1), h + (LANE + 2 - h) * s


def lying(T, p, art):
    for size, x, y in ahead(p, art):
        rows = FAR[size]
        T.sprite(rows, round(x - size / 2), round(y) + (rows[-1].count('s') > 0), CRAB)


def hero(T, p, art):
    how, x, y, tail = at_pose(CRABS, p)
    if how != 'dome':
        crab(T, how, x, y, tail, p // 2)
        return
    go = p >= FIRST
    x, sway = walked(p), (0, 0, 1, 0)[p % 4] if go else 0
    if p > 23:
        return
    C = Tones()
    crab(C, 'dome', x, y + sway, tail=(0, 1, 2, 1)[p % 4] if go else tail, legs=p % 2 + 1 if go else 0)
    on = C.step >= 0
    # the water closes over it: the rim goes under first, the ridge last, and what is under shows as a shade for a while
    deep = np.clip(shore(p, art)[y] / 16.0, 0, 2)[None, :] * np.ones((N, 1))
    high = np.where(XX < x, .55 if p < 21 else 0, 1 - ((XX - x - 9) / 11) ** 2 * .8 - ((YY - y + 1) / 7.5) ** 2 * .8)
    under = on & (deep + ((YY - y) / 16) ** 2 * (deep > 0) > np.maximum(high, .04))
    for i, name in enumerate(C.names):
        T.put(on & ~under & (C.name == i), name, C.step)
    if p < 22:
        T.put(under, 'dl_baysilver', {20: 2.75, 21: 3.25}.get(p, 2.5))


#        the girl: pose, near hand, far hand (columns from her heel, rows from her soles), rows her head bobs
KNEE, GRIP, REST = ((11.0, -5.6), None), ((14.8, -2.3), (15.4, -7.0)), ((5.4, -4.1), None)
HELLO, AGAIN = ((10.2, -15.8), None), ((11.6, -15.05), None)          # only the forearm tilts
HERS = {0: ('gaze', *REST), 1: ('crouch', *KNEE), 2: ('reach', *GRIP), 3: ('bend', (13.2, -5.2), (14.6, -7.4)), 4: ('bend', (14.6, -7.6), (16.0, -9.2)), 7: ('reach', (16.0, -6.8), (17.2, -8.8)), 8: ('reach', (15.6, -6.0), (17.0, -9.0)),
        9: ('reach', (15.9, -4.2), (18.2, -7.8)), 10: ('reach', (15.0, -5.8), (17.6, -8.6)), 11: ('crouch', (9.6, -6.2), None), 12: ('gaze', *REST), 16: ('proud', *REST), 17: ('wave', *HELLO), 18: ('wave', *AGAIN), 19: ('wave', *HELLO), 20: ('wave', *AGAIN),
        21: ('stand', *REST), 22: ('gaze', *REST), 25: ('look', *REST)}
HEEL, SOLE = 3, 51


def child(T, p, part):
    """part 0: the arm farther from us, which goes behind the shell; part 1: all the rest."""
    pose, near, far = at_pose(HERS, p)
    if p > 26:
        pose, near, far = (('step', (6.4, -4.6), None), ('stand', (5.0, -4.1), None))[p % 2]
    if not part:
        if far:
            sx, sy = POSE[pose][5]
            limb(T, (HEEL + sx + 1.6, SOLE + sy), (HEEL + far[0], SOLE + far[1]), far=True)
        return
    G = Tones()
    girl(G, pose, HEEL, SOLE, near)
    on = G.step >= 0
    # her image in the wet sand
    for y in range(1, 11):
        T.lift((YY == SOLE + y) & on[SOLE + 1 - round(y * 1.4)][None, :] & (T.name == T.index('dl_biscuit')), -.5)
    for i, name in enumerate(G.names):
        T.put(on & (G.name == i), name, G.step)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    sky(T, p, art)
    beach(T, p, art)
    track(T, p, art)
    lying(T, p, art)
    over = p == 2                                                 # her fingers lie over the far rim; later they are behind the shell
    if not over:
        child(T, p, 0)
    hero(T, p, art)
    if over:
        child(T, p, 0)
    child(T, p, 1)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'right side up')


if __name__ == '__main__':
    skies = {'grey cloud over the bay': [(y, pk.shade('dl_baysilver', s)) for y, s in ((0, 0), (22, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
