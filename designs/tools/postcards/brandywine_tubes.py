"""brandywine-tubes: five friends in fat inner tubes drift down the Brandywine under big trees, hand on foot, and a heron looks after every one of them; one of the Delaware series, held for the week of 28 May 2029, on a 64x64 LED panel.

The picture. Late spring on the Brandywine Creek in northern Delaware, in the deep green shade of the wood. The boughs hang low over the far bank, a big sycamore with plates of olive and pale bark stands on a corner of ours, and in a few places the sun comes through and lies on the leaves and flat on the water. Along the bottom drifts a string of bright rubber rings, yellow, teal, orange, pale pink and sky blue, with somebody lying in each, knees over the edge, in a T-shirt and shorts. Behind them, on a stone in the river, stands a great blue heron.

The story (48 frames at 200 ms; everything floats, so there is no shared beat). Each friend has a hand on the foot of the one behind and so the string holds together. The heron looks upstream at whoever is coming, turns its head as the ring goes by, looks after it, and turns back for the next: four times the same. The last of the string is asleep under a straw hat, and that tube turns, slowly, once round in a loop. The friend in front does not let go and holds whatever comes round: a hand, then a foot. By the heron the sleeper comes past facing us with the feet in the water, and the heron bends its neck, puts its head down for a closer look and turns it after them, still bent. Then there is only water by the stone, the heron shoots up and looks upstream again, and there are the toes of the one in front.

How the loop closes. The river carries everything two columns a frame, 96 in a loop: five rings at 16 columns and the open water behind them. So the string has moved on by exactly its own length and its gap, the sleeper has turned once, the half with the head towards us while the tube is off the panel, and the leader comes in at the left while the loop runs, not at its seam. The strokes on the water travel at the same speed; the spots of sun stay, since the gaps in the leaves do.

The face. The light text pair stands on the shade under the trees, which on the face has no lit boughs behind it; the trunk is narrower and stands further left, and the leaves in the sun are kept to the right edge below the date. The river, the friends and the heron are the same in both versions, and nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read unless it says otherwise. National Park Service, First State National Historical Park: people tube down the Brandywine through the park, between Smith Bridge and Thompson's Bridge in one to two hours and from further up in the better part of a day, slower when the water is low, and summer is the busy time. Audubon: the great blue heron is 1.0 to 1.4 m long, with a whitish head and a black stripe, and stands still or walks slowly. Missouri Department of Conservation: slate-blue body, black plumes behind the eye, yellowish bill, reddish thighs and dark lower legs. From search extracts only: the neck held in an S at rest (United States Geological Survey), sycamores in the flood-plain wood (Brandywine Conservancy), and tubes of about 1.2 m as the usual size sold for rivers.

Sizes. 12.5 px to the metre: a ring is 15 columns, 1.2 m; a friend with bent knees 17 or 18, 1.4 m; the heron 17 rows, 1.36 m, a very big one. It stands a little further off than the rings and would be smaller still if the picture were strict.

Where it departs from them. The Park Service tells everybody to wear a well-fitting life jacket at all times; the friends here wear T-shirts and shorts. The river runs at about 0.8 m a second, quicker than the lazy stretches. A wild heron would most likely fly off when five people came by within two metres, and that it follows them with its head, or bends down to a sleeper, is the joke and not an observation. The place is no particular bend.

Set here: the tube and the lying figure as one drawing each, coloured by a table (`WHO`, `RUBBER`), and the sleeper drawn by hand from five sides (`TURN`); the heron's heads with their necks (`LOOK`), four on the raised neck and three on the bent one.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'brandywine-tubes'
FRAMES, SPEED = 48, 200
META = {"title": "Slow River", "category": "creative",
        "description": "Five friends in fat inner tubes drift down the shady Brandywine in Delaware, each with a hand on the next one's foot. One of them is asleep and turning slowly, and whoever is in front holds on to a foot or a hand, whichever comes round. On a stone stands a great blue heron. It looks after every one of them, and for the sleeper it bends right down. "
                       "#delaware #brandywine #tubing #heron #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_lowpasture': pk.make_ramp(['#1E3A34', '#3C6434', '#789438', '#BCBC4C', '#F0DA7C', '#FFF6CC']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'dl_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'dl_rosehedge': pk.make_ramp(['#0C222E', '#18403C', '#306449', '#67925C', '#ACC484', '#EAF0C8']),
    'dl_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'dl_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_heronblue': pk.make_ramp(['#161E34', '#344460', '#5C7090', '#8E9EB4', '#C6CED2', '#F6F6EE']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'dl_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'dl_planebark': pk.make_ramp(['#2C2E34', '#4C5048', '#747660', '#A09E80', '#CCC6A6', '#F2ECD4']),
})
# drawn in quarter steps
FINE = ('dl_hollowshade',)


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


BEATS = FRAMES                                                            # everything floats, so the river moves on in every frame
WAY = 96                                                                  # columns the river carries things in one loop, two a frame: five tubes and the open water behind them
PITCH = 16                                                                # columns from one tube to the next: an arm's reach
FOOT = 62                                                                 # the lowest row of the tubes


def drift(k):
    """How many columns the river has carried everything at frame k."""
    return WAY * (k % FRAMES) // FRAMES


# ---- a tube, 15 columns by 8 rows, always the same drawing: it is round. L lit edge, m body, d shaded edge, w the seat in the hole
TUBE = ['...LLLLLLLLL...',
        '.LLmmmmmmmmmmm.',
        'mmmmwwwwwwwmmmm',
        'mmmwwwwwwwwwmmm',
        'mmmmwwwwwwwmmmm',
        'mmmmmmmmmmmmmmm',
        '.ddmmmmmmmmmdd.',
        '...ddddddddd...']
#        each tube's ramp and its steps for lit edge, body and shaded edge
RUBBER = (('dl_cloth_yellow', 5.4, 4.3, 3), ('dl_cloth_teal', 5.6, 4.4, 3), ('dl_tangerine', 5.4, 4.2, 2.8), ('dl_peony', 6.6, 5.4, 3.4), ('dl_shirtblue', 6.4, 5, 3.2))
#        the friends, the one in front first: skin, hair, T-shirt, shorts, sandals
WHO = ((('dl_skinumber', 6), ('dl_hair', .8), ('dl_coral', 5), ('dl_denim', 4), ('dl_shirtblue', 2.2)),
       (('dl_skinlight', 5.4), ('dl_ginger', 3.2), ('dl_shirtblue', 4), ('dl_mustard', 4), ('dl_cloth_plum', 5)),
       (('dl_skinolive', 5), ('dl_hair', 3.4), ('dl_cloth_green', 6), ('dl_denim', 5), ('dl_violetshade', 6)),
       (('dl_skinchestnut', 5), ('dl_hair', 1.2), ('dl_cloth_yellow', 5), ('dl_cloth_teal', 4), ('dl_cloth_teal', 6.4)),
       (('dl_skinwheat', 5.6), ('dl_hair', 8.4), ('dl_cloth_plum', 5), ('dl_denim', 1.8), ('dl_coral', 5.6)))
SLEEPER = 4
# ---- somebody lying in a tube with the feet to the right; the drawing starts two columns left of the tube, and its last row is the tube's last but one
BODY = ['.....................',
        '....ss...............',
        '..tttttrrrrrss.......',
        '..tttttt...ssss..o...',
        '...tttttt.pppssssoo..',
        '....tttttppppssssoo..',
        '......tttpppp..ooo...',
        '................oo...',
        '.....................']
#        four heads, tilted back a little: short curls, a ponytail, cropped hair, a bob
HEADS = [['..hhhh.', '.hhhhhh', 'hhhhss.', 'hhhses.', 'hhhsssn', '..sss..'],
         ['..hhhh.', '.hhhhs.', 'hhhsss.', 'hhhses.', 'h.ssssn', 'h.sss..'],
         ['..hhhh.', '.hhhhs.', '.hhsss.', '.hhses.', '..ssssn', '..sss..'],
         ['..hhhh.', '.hhhhs.', 'hhhsss.', 'hhhses.', 'hhhsssn', 'hhsss..']]
# ---- the sleeper from five sides, one after the other as the tube turns; 19 columns, two more than the tube on each side
TURN = {'e': ['...................',
              '....HHH............',
              '...HHHHH...........',
              '..hHHHHHHH.........',
              '..hhssxs...........',
              '..hsssssn..........',
              '....sss............',
              '..tttttttrrrss.....',
              '..uutttttt.ssss..o.',
              '..uuttttt.pppssssoo',
              '..sttttttppppssssoo',
              '.s....tttppss..ooo.',
              'ss..............oo.',
              '...................',
              '...................'],
        'se': ['...................',
               '......HHH..........',
               '.....HHHHH.........',
               '....HHHHHHH........',
               '....hQQQQQ.........',
               '....hsssss.........',
               '......sss..........',
               '.....tttttt........',
               '.....svttttts......',
               '....s.ttttt..s.....',
               '..ss...ppppp..sss..',
               '..s.....ppppp...s..',
               '.........sssss.....',
               '..........sssss....',
               '...........oooo....'],
        's': ['...................',
              '........HHH........',
              '.......HHHHH.......',
              '......HHHHHHH......',
              '......hQQQQQh......',
              '......hsssssh......',
              '........sss........',
              '......ttttttt......',
              '.....sstttttss.....',
              '....s..ttttt..s....',
              '..ss...ppppp...ss..',
              '..s....ppppp....s..',
              '.......ssqss.......',
              '.......ssqss.......',
              '.......ooqoo.......'],
        'sw': ['...................',
               '..........HHH......',
               '.........HHHHH.....',
               '........HHHHHHH....',
               '.........QQQQQh....',
               '.........sssssh....',
               '..........sss......',
               '........tttttt.....',
               '......ssttttss.....',
               '.....s..tttt..s....',
               '...ss..ppppp...ss..',
               '...s..ppppp.....s..',
               '.....sssss.........',
               '....sssss..........',
               '....oooo...........'],
        'w': ['...................',
              '..........HHH......',
              '.........HHHHH.....',
              '.......HHHHHHHh....',
              '.........sxsshh....',
              '........nsssssh....',
              '..........sss......',
              '...ss...tttttt.....',
              '..ssss..tttts......',
              '..ssspppttttts.....',
              '.sss.ppppttttssss..',
              'oss...ppptttt...s..',
              'oo.................',
              '...................',
              '...................']}
#        the first frame of each side. The other half of the turn happens while the river carries the tube off the panel and in again
ROUND = {0: 'w', 5: 'sw', 11: 's', 17: 'se', 23: 'e', 38: 'w'}


def legend(i):
    skin, hair, shirt, shorts, shoe = WHO[i]
    r, a, b, c = RUBBER[i]
    return {'s': skin, 'n': skin, 'e': ('dl_hair', 0), 'x': (skin[0], skin[1] - 2.4), 'h': hair, 'r': (skin[0], skin[1] - .5), 't': shirt, 'u': (shirt[0], shirt[1] - (.4 if i in (2, 3) else .8)), 'v': (shirt[0], shirt[1] - .3), 'p': shorts, 'o': shoe,
            'H': ('dl_straw', 4.4), 'J': ('dl_straw', 3), 'q': (skin[0], skin[1] - .6), 'Q': (skin[0], skin[1] - 1.2), 'L': (r, a), 'm': (r, b), 'd': (r, c), 'w': ('dl_rosehedge', 2) if i == SLEEPER else (r, c)}


def friend(T, i, x, side):
    g = legend(i)
    T.sprite(TUBE, x, FOOT, g)
    if i == SLEEPER:
        T.sprite(TURN[side], x - 2, FOOT, g)
    else:
        T.sprite(BODY, x - 2, FOOT - 1, g)
        T.sprite(HEADS[i], x - 2, FOOT - 8, g)


def arm(T, i, x):
    """The near arm: sleeve down over the tube's end, elbow, forearm level to the one behind."""
    g = legend(i)
    for dx, dy, c in ((0, -7, 'u'), (1, -7, 'u'), (0, -6, 'u'), (1, -6, 'u'), (1, -5, 'u'), (2, -5, 'u'), (1, -4, 's'), (0, -4, 's'), (-1, -4, 's'), (-1, -3, 's')):
        T.dot(x + dx, FOOT + dy, *g[c])


def place(i, k, lap=0):
    """The first column of friend i's tube at frame k."""
    return drift(k) + 60 + lap * WAY - PITCH * i


def chain(T, k):
    side = ROUND[max(q for q in ROUND if q <= k)]
    at = [(i, x) for lap in (-1, 0, 1) for i in range(5) for x in (place(i, k, lap),) if -24 < x < 70]
    for i, x in sorted(a for a in at if a[1] < N + 2 and a[1] > -20)[::-1]:
        friend(T, i, x, side)
    for i, x in at:
        T.lift((YY == FOOT + 1) & (XX >= x + 3) & (XX <= x + 12), -1.2)
        if i != SLEEPER:
            arm(T, i, x)


# ---- the heron. Its body never moves; four heads on the raised neck and three on the bent one. w white, k black, y bill, g neck, G shaded neck
HERON = ['....gg.......',
         '....gGbbb....',
         '....gGbbbbb..',
         '.....GBbbbbb.',
         '......BBbbbbB',
         '.......BBB.BB',
         '.......r.r...',
         '.......l.l...',
         '.......l.l...',
         '......ll.ll..']
#        head and neck from row 28 down to where the body begins or, for a bill, beyond; column 0 is eleven columns left of the neck's
RAISED = ['..........gg.....'] * 3
LOOK = {'left': ['........wwkk.....', '...yyyywekkkkk...', '........wwg......', '.........gg......'] + RAISED,
        'half left': ['.........wkk.....', '........ewwkkk...', '.......ywwwg.....', '.....yyy.gg......'] + RAISED,
        'half right': ['........kkw......', '......kkkwwe.....', '........gwwwy....', '.........gg.yyy..'] + RAISED,
        'right': ['.......kkww......', '....kkkkkewyyyy..', '........gww......', '.........gg......'] + RAISED,
        'low left': [''] * 3 + ['......wwkk', '.....wewkkkk', '....ywwwgggg', '..yy....gggg', '.y'],
        'low middle': [''] * 3 + ['..........kkw', '........kkkwwe', '..........gwwy', '..........gg..yy'],
        'low right': [''] * 3 + ['............kkww', '..........kkkkwew', '..........ggggwwwy', '.........gggg.....yy', '....................yy']}
NECK = 40                                                                 # the column of the heron's neck
PLUME = {'w': ('dl_heronblue', 7.6), 'k': ('dl_heronblue', .4), 'e': ('dl_cloth_yellow', 6), 'y': ('dl_cloth_yellow', 4), 'g': ('dl_heronblue', 6.2), 'G': ('dl_heronblue', 5), 'b': ('dl_heronblue', 4.6), 'B': ('dl_heronblue', 3.2),
         'r': ('dl_ginger', 3), 'l': ('dl_heronblue', 2.6)}


def looks(k):
    """Where the heron looks at frame k: after whoever is passing, then back to the next; for the sleeper it bends down."""
    for lap in (-1, 0, 1):
        for i in range(5):
            r = place(i, k, lap) + 7 - NECK
            if -8 <= r < (24 if i == SLEEPER else 8):
                if i == SLEEPER and r >= -6:
                    return 'low left' if r < 2 else 'low middle' if r < 6 else 'low right'
                return 'left' if r < -4 else 'half left' if r < 0 else 'half right' if r < 4 else 'right'
    return 'left'


#        the stone: rows of (first column, last column, step), the last one its wet foot
STONE = ((36, 43, 6), (34, 47, 5.2), (33, 48, 4.2), (32, 49, 2.6))


def heron(T, k):
    y = 44
    for i, (a, b, step) in enumerate(STONE):
        T.put((YY == y + i) & (XX >= a) & (XX <= b), 'dl_greystone', whole(step - .8 * (XX > 43 + i) + .8 * (vn(XX, YY * 2, 2.5, 3) > .6), 2))
    for x, n in ((29, 3), (50, 4)):
        T.lift((YY == y + 3) & (XX >= x) & (XX < x + n), .8)
    T.sprite(HERON, NECK - 6, y, PLUME)
    head = LOOK[looks(k)]
    T.sprite(head, NECK - 11, y - 17 + len(head), PLUME)


# ---- the wood: deep shade, big trees that hang over the river, a few places where the sun comes through
SHADE = {False: ((0, .8), (12, 1.6), (25, 2.6), (33, 2.8)), True: ((0, 1.2), (12, 1.8), (24, 2.4), (32, 2.6))}
SHORE = {False: 35, True: 34}                                             # the row where the hanging leaves meet the water
#        boughs of leaves: middle, half width, half height, step; painted in this order
BOUGHS = {False: ((2, 3, 9, 5, 1.8), (62, 5, 9, 6, 1.9), (13, 32, 9, 3, 3.4), (30, 34, 12, 3, 3.0), (52, 33, 13, 4, 3.4), (1, 29, 5, 4, 3.6), (63, 28, 6, 5, 3.6)),
          True: ((30, 26, 13, 6, 2.8), (12, 27, 10, 6, 3.2), (54, 26, 13, 8, 3.0), (30, 32, 12, 4, 3.4), (50, 32, 15, 4, 3.6), (14, 33, 9, 3, 3.6),
                 (44, 2, 13, 6, 3.6), (60, 7, 10, 7, 4.0), (22, 3, 15, 6, 3.8), (3, 6, 11, 7, 4.2), (34, 9, 10, 4, 4.2), (14, 12, 8, 4, 4.4), (52, 14, 8, 4, 4.4))}
#        leaves in the sun: (first column, row, columns)
SUNLIT = {False: ((0, 26, 3), (1, 27, 3), (59, 25, 4), (61, 26, 3), (58, 30, 3)),
          True: ((28, 6, 6), (30, 7, 6), (29, 8, 3), (11, 10, 5), (10, 11, 7), (13, 12, 3), (52, 11, 5), (51, 12, 7), (54, 13, 3), (58, 2, 5), (60, 3, 4))}


def bough(T, cx, cy, a, b, step):
    """A bough's leaves: a flat cushion with a ragged hem, lighter along its upper side, darker below."""
    u, v = (XX - cx) / a, (YY - cy) / b
    on = u * u + v * v + .5 * (vn(XX, YY, 2.2, 5) - .5) < 1
    T.put(on, 'dl_hollowshade', whole(step - .9 * v + .7 * (vn(XX / 1.6, YY, 1.7, 8) - .5), 2))


def trunk(T, x, foot, wide, step, lean):
    """A sycamore on a corner of the bank: round in its shade, olive plates of bark over the pale young bark, broad at the foot."""
    T.put((YY >= foot - 3 + (XX / (x + wide + 2)) ** 3 * 4) & (YY <= foot + 2) & (XX <= x + wide + 4 - (YY - foot).clip(0) * 2), 'dl_livewoods', whole(2.6 - .5 * (YY - foot) + 1.2 * (vn(XX, YY, 1.8, 6) > .6), 2))
    c = x + lean * (foot - YY)
    half = wide / 2 + np.clip(YY - foot + 5, 0, 5) ** 1.5 / 4
    on = (np.abs(XX - c) <= half) & (YY <= foot)
    T.put(on, 'dl_planebark', whole(step - 1.2 * (XX - c) / half + 2 * (vn(XX / 1.3, YY / 1.7, 2.0, 11) > .56), 2))


def wood(T, k, art):
    T.put(YY >= 0, 'dl_hollowshade', whole(np.interp(YY, *zip(*SHADE[art])), 4))
    if art:
        for x, w, st in ((25, 2, 1.6), (47, 3, 1.4), (35, 1, 1.8)):
            T.put((np.abs(XX - x - .04 * (YY - 20)) <= w / 2) & (YY > 8), 'dl_hollowshade', st)
    for c in BOUGHS[art]:
        bough(T, *c)
    for x, y, n in SUNLIT[art]:
        T.put((YY == y) & (XX >= x) & (XX < x + n), 'dl_lowpasture', whole(5.4 - 1.4 * (np.minimum(XX - x, x + n - 1 - XX) < 1), 2))


# ---- the river: level strokes that travel with it, and flat spots of sun that stay where the leaves let the light through
STROKES = ((2, 38, 7, .6), (20, 41, 9, -.5), (33, 39, 5, .6), (47, 43, 8, .6), (58, 37, 6, -.5), (66, 46, 9, .6), (74, 40, 7, .6), (85, 44, 10, -.5), (91, 38, 5, .6), (12, 47, 8, .6), (52, 47, 6, -.5),
           (26, 50, 9, .6), (72, 52, 11, .6), (44, 53, 7, .6), (5, 58, 6, .6), (80, 60, 12, .6), (90, 62, 8, .6), (8, 63, 14, -.6), (30, 63, 12, .6), (50, 63, 13, -.6), (70, 63, 10, .6))
SPOTS = {False: ((13, 40, 9), (11, 41, 13), (16, 42, 6), (54, 38, 8), (56, 39, 7), (26, 37, 4)),
         True: ((13, 39, 9), (11, 40, 13), (16, 41, 6), (54, 37, 8), (56, 38, 7), (24, 36, 5))}


TREE = {False: (2, 44, 7, 3.6, .02), True: (5, 44, 8, 4, .05)}


def river(T, k, art):
    h = SHORE[art]
    T.put(YY >= h, 'dl_rosehedge', whole(np.interp(YY, (h, 44, 47, 48, 54, 55, 57, 63), (1.3, 1.6, 1.8, 2.6, 2.8, 3.2, 3.6, 4)), 4))
    d = drift(k)
    for x, y, n, by in STROKES:
        a = (x + d) % WAY - 16
        T.lift((YY == y) & (XX >= a) & (XX < a + n), by)
    for i, (x, y, n) in enumerate(SPOTS[art]):
        T.put((YY == y) & (XX >= x) & (XX < x + n), 'dl_lowpasture', whole(6.8 - 1.8 * (np.minimum(XX - x, x + n - 1 - XX) < 1 + i % 2), 2))


def scene(k, art):
    k = k % FRAMES
    T = Tones()
    wood(T, k, art)
    river(T, k, art)
    trunk(T, *TREE[art])
    heron(T, k)
    chain(T, k)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'slow river')


if __name__ == '__main__':
    skies = {'deep shade under the trees': [(y, pk.shade('dl_hollowshade', s)) for y, s in ((0, .8), (12, 1.8), (22, 2.75))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
