"""cows-and-cones: people stand in line for ice cream, and along the fence beside them the cows stand in line too and turn their heads after a small boy's cone; one of the Delaware series, for 2 June 2028, on a 64x64 LED panel.

The picture. Late gold light at a dairy farm near Hockessin. At the right a small wooden stall with a teal flap, a counter, one server in a teal cap and an apron, and a dark board with a drawn cone. Five people stand in line before it: a brown-haired woman in a plum dress, a red-haired teenager in denim, a teenager with a black bob in coral, a tall man with a black beard in a sage shirt, and an old woman with white hair in a bun and a teal cardigan. Some have folded their arms, two have a hand in a pocket. The sixth is a small boy in a yellow T-shirt, the son of the woman in front, and he has the cone. Behind them runs a fence of two level boards, and over it look the heads of five brown cows, who stand in the same order, one behind another, their noses toward the stall. Their bodies are in the shade, one dark tone for all, so that the people's faces stand out before them; the heads and necks have the light. One is lighter and has a tuft, one is darker and still chews a blade of grass. In the art version one sees what lies behind: a barn, a silo, dark trees and the evening sky.

Why the cows stand so. Their bodies stand one behind another along the fence, which makes a line of them, and close enough for each head to come in front of the next one's shoulder, so that five heads fit over the board and can all be seen turning.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The boy gets his cone and walks off along the line with it. His mother moves up into the place he leaves, and then everybody behind her moves up; behind the fence the cows do the same, one after another. All the while their heads follow the cone, from the side to the front and over to the other side. At the end of the line he stops and looks up at the last cow. She puts her neck down over the fence and her tongue out. He takes a lick, and another, and puts the end of the wafer in his mouth, and nothing is left. All five cows lick their noses. So he goes back, with empty hands, for another cone. The line sees him coming and makes room: everybody takes a step back, and so does every cow.

How the loop closes. The same boy comes back to the same counter and holds up an open hand, the step back undoes the step up, and the server puts a new cone into it. That is the first frame. Nobody else has been served, on either side of the fence.

The face. The light text pair stands on the plain dark trees behind the pasture. People, cows and stall are the same as in the art version and stand six rows lower, everybody whole below row 28; nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. Potawatomi Zoo and Wikipedia: Jersey cows stand 115 to 120 cm at the shoulder, are all shades of brown, often fawn, with a lighter band round the muzzle and a dark tail. Delaware Department of Agriculture: ice cream is made and sold on several farms of the state, two of them in New Castle County. University of Georgia Extension: a fence of boards one inch by six with posts 8 to 10 feet apart, 54 to 60 inches high. Frontiers in Veterinary Science: of 200 dairy cows on one farm those at the front and at the rear kept their places in the milking queue most firmly. A maker's list: a sugar cone is 4 5/8 inches high and 1 7/8 inches across.

Sizes. The people stand at about 9 px to the metre: the women and teenagers 15 rows, the man 16, the boy 11. The fence is 12 rows high, 1.35 m. A cow's head of half a metre would be 5 px and is drawn 9 or 10, about twice too large, as its turning is the story; the shoulders are at about the right height. The wafer would be 1 px high and is drawn 3, 6 with its scoop, more than three times too large.

Where it departs from them. No page that was read says that cows follow a cone with their eyes, or all turn at once. The fence has two boards where a real one has three or four. Cows would stand less neatly, and further apart. Ice cream is not for cows: she gets none.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cows-and-cones'
FRAMES, SPEED = 48, 200
META = {"title": "The Other Queue", "category": "creative",
        "description": "Late sun at a dairy farm near Hockessin, Delaware. People stand in line for ice cream at a small wooden window, and behind the fence beside them the brown cows stand in line too. A small boy walks past with his cone and every head turns after it. He stops in front of the last cow, looks up, and eats it all. The cows lick their noses. Then he goes back for another scoop, and both lines politely take a step back. "
                       "#delaware #cows #icecream #farm #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_lowpasture': pk.make_ramp(['#1E3A34', '#3C6434', '#789438', '#BCBC4C', '#F0DA7C', '#FFF6CC']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_goldevening': pk.make_ramp(['#1E3658', '#4A5A78', '#9A8A8C', '#E2AE78', '#FFD98A', '#FFF8D8']),
    'dl_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'dl_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'dl_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_wetbrick': pk.make_ramp(['#2A1430', '#582A3A', '#8E4840', '#BC7660', '#DCAE98', '#F6E6DC']),
    'dl_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'dl_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'dl_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
    'dl_lynx': pk.make_ramp(['#1E1620', '#563626', '#936232', '#C08E50', '#E0BE88', '#FAECD0']),
})
# drawn in quarter steps
FINE = ('dl_goldevening',)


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


# ---- the plan, in the rows of the face; the art version stands UP rows higher and shows more meadow in front and the farm behind
UP = {False: 0, True: 6}
RAIL, FEET = 39, 53                                                      # the upper row of the fence's top board, and the row the people in line stand on
G = 'dl_lowpasture'


def backdrop(T, art):
    u = UP[art]
    if art:
        farm(T)
    else:
        T.put(YY < 30, G, whole(np.interp(YY, (0, 12, 24, 27), (.2, .4, .6, 1.0)), 4))
        for x in range(N):                                                # the tops of the last hedge before the pasture, lit from behind
            h = 26 + int(2.2 * vn(x / 4.0, 0, 1.0, 3))
            if x < 10 or x > 54 or h >= 28:
                T.put((XX == x) & (YY >= h) & (YY < 32), G, 1.6)
    t = 28 - u
    T.put((YY >= t) & (YY < 50 - u), G, whole(np.interp(YY + u, (29, 33, 49), (2.8, 3.0, 3.2)) + .5 * (vn(XX / 6.0, YY, 1.0, 5) > .62), 2))
    T.put((YY >= 50 - u), G, whole(np.interp(YY + u, (50, 54, 64, 72), (5.0, 5.2, 4.6, 4.2)) + .5 * (vn(XX / 5.0, YY / 1.2, 1.0, 9) > .6), 2))


def ground(T, u):
    """The stall's long shadow and a few daisies."""
    for r in range(1, 6):
        T.lift(box(52 - 3 * r, 54 - u + r, 63 - 2 * r, 54 - u + r), -1.0)
    for x, y in ((4, 60), (17, 67), (33, 66), (46, 64), (58, 61), (9, 69), (27, 69), (52, 68)):
        T.dot(x, y - u, G, 8.0)


def farm(T):
    """Behind the art version's pasture: evening sky, a barn with a silo, and dark trees whose right sides have the sun."""
    T.put(YY < 24, 'dl_goldevening', whole(np.interp(YY, (0, 5, 10, 15, 20), (2.4, 4.0, 5.6, 7.0, 8.0)), 4))
    for y, x0, x1 in ((3, 24, 41), (4, 28, 47), (7, 5, 17), (8, 36, 50)):
        T.lift(box(x0, y, x1, y), 1.0)
    W, R = 'dl_fencewhite', 'dl_wetbrick'
    for r, half in ((8, 1), (9, 2)):                                      # the silo: a round roof on a pale shaft
        T.put(box(30 - half, r, 31 + half, r), 'dl_hardstone', 3.4)
    T.put(box(28, 10, 33, 22), 'dl_hardstone', whole(np.interp(XX, (28, 33), (4.0, 6.4)), 2))
    for r in range(9, 14):                                                # the barn's long roof, then its boards with the light on them
        T.put(box(15 - (r - 9) // 2, r, 27, r), R, 2.6)
    T.put(box(14, 14, 27, 22), W, 5.0)
    T.put(box(14, 14, 27, 14), W, 3.4)
    T.put(box(18, 17, 21, 22), R, 2.0)
    T.put((YY >= np.interp(XX, (0, 4, 13, 14, 34, 35, 42, 48, 53, 58, 63), (9, 12, 20, 20, 20, 18, 14, 9, 8, 4, 7))) & (YY < 24), G, 1.0)
    for x, y, r in ((1, 11, 5), (6, 15, 5), (11, 18, 3), (37, 17, 3), (41, 14, 4), (46, 12, 4), (50, 8, 4), (55, 11, 4), (58, 5, 5), (63, 9, 5), (46, 18, 3), (54, 17, 3), (61, 16, 3)):
        d = np.hypot(XX - x, (YY - y) * 1.15) + 1.8 * vn(XX / 1.6, YY / 1.6, 1.0, x)
        T.put(d < r, G, 1.0)
        T.put((d < r) & (XX - x - (YY - y) > .5), G, 1.8)
        T.put((d < r - .6) & (XX - x - (YY - y) > r * .8), G, 3.2)
    T.put((YY >= 20) & (YY < 24), G, 1.4)


# ---- the cows. Heads by hand in five views: L and R from the side, l and r half turned, F to us
_R = ['...hhB......', 'dDDBBBB.....', '.dDDBkBL....', '..DDBBBLL...', '..DDBBBBLL..', '...DDBBBBWW.', '....DDBBBWNN', '......DDBWNN', '.........WWn']
_r = ['...hhhB....', 'dDDBBLLBDd.', '.dDBkLLBk..', '...BBBLLB..', '...DBBLLB..', '....DBBLB..', '....DWWWWW.', '....DWWNNN.', '.....DWNNN.', '......WWW..']
_F = ['...BhhhB...', 'dDDBLLLBDDd', '.dDkLLLkDd.', '...BBLBB...', '...BBLBB...', '...DBLBD...', '...WWWWW...', '...WNNNW...', '...WNNNW...', '....WWW....']


def turned(rows):
    n = max(map(len, rows))
    return [r.ljust(n, '.')[::-1] for r in rows]


COWHEAD = {'R': (_R, -4), 'r': (_r, -5), 'F': (_F, -5), 'l': (turned(_r), -5), 'L': (turned(_R), -7)}
#      column of each cow's head while the boy is at the window, and how light its coat is
COWS = ((6, .1), (15, .8), (24, -.8), (33, .3), (43, -.2))
SHADE = ('dl_lynx', 1.4)                                                 # their bodies, in the shade behind the people: one tone for all
STEP = 4


def coat(by):
    c = lambda s: ('dl_lynx', s + by)
    return dict(B=c(4.8), L=c(5.8), D=c(3.6), d=c(2.6), h=c(2.6), N=('dl_lynx', .8), n=('dl_lynx', 2.0), W=('dl_lynx', 8.6), k=('dl_lynx', 0), b=c(3.4), t=('dl_coral', 6.0))


def cow(T, i, x, u):
    """One cow behind the fence: body and legs in the shade, only the neck in the light, so that the people's faces stand out before them."""
    y = 28 - u
    T.put(box(x - 11, y + 7, x + 3, y + 16), *SHADE)
    T.put(box(x - 12, y + 8, x - 12, y + 16), *SHADE)
    T.put(box(x - 10, y + 6, x - 2, y + 6), *SHADE)
    for a in (-11, -7, -1, 2):
        T.put(box(x + a, 43 - u, x + a + 1, 50 - u), *SHADE)
    T.put(box(x - 2, y + 5, x + 3, y + 8), *coat(COWS[i][1])['b'])        # the neck


def cowhead(T, i, x, view, u, reach=0, tongue=0, lick=False):
    """The head over the top board. reach: rows by which the neck comes down over the fence; tongue: how far it hangs out; lick: it is on its own nose."""
    C = coat(COWS[i][1])
    y = 28 - u
    rows, dx = COWHEAD[view]
    if reach:
        T.put(box(x - 3, y + 5, x + 2, y + 5 + reach), *C['b'])
    foot = y + reach + len(rows) - 1
    T.sprite(rows, x + dx, foot, C)
    if i == 1:                                                            # a tuft that stands up
        T.dot(x - 2 * (view == 'R') + 2 * (view == 'L'), y + reach, *C['d'])
    if i == 2:                                                            # a blade of grass she is still chewing
        a, d = {'L': (-4, 1), 'l': (0, 1), 'F': (2, 1), 'r': (0, -1), 'R': (4, -1)}[view]
        T.dot(x + a, foot, G, 6.6)
        T.dot(x + a + d, foot, G, 6.0)
    if tongue or lick:
        a = {'L': -7, 'l': -4, 'F': 0, 'r': 4, 'R': 7}[view]
        T.put(box(x + a, foot, x + a + (view in 'lr'), foot + tongue) if tongue else box(x + a, foot - 2, x + a, foot - 1), *C['t'])


def fence(T, u):
    W = 'dl_bridgeboards'
    for x in (4, 21, 38):
        T.put(box(x, RAIL + 2 - u, x + 1, 50 - u), W, 3.4)
    for y in (RAIL, RAIL + 6):
        T.put(box(0, y - u, 52, y - u), W, 5.0)
        T.put(box(0, y + 1 - u, 52, y + 1 - u), W, 3.6)


# ---- the people. s skin, m its shade, e eye, r hair, R its light, c shirt, a the near sleeve, t trousers, u the far leg, k shoe
def ink(skin, tone, hair, h, shirt, legs, shoe):
    return dict(s=(skin, tone), m=(skin, tone - 1.0), e=('dl_hair', .4), r=(hair, h), R=(hair, h + 1.2), c=shirt, a=(shirt[0], shirt[1] - 1.2),
                t=legs, u=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.4), w=('dl_cloth_white', 8.0))


WHO = {'mother': ink('dl_skinolive', 5.4, 'dl_hair', 5.4, ('dl_cloth_plum', 4.4), ('dl_skinolive', 5.0), ('dl_hair', 2.0)),
       'red': ink('dl_skinlight', 5.8, 'dl_ginger', 4.0, ('dl_denim', 5.0), ('dl_denim', 1.8), ('dl_cloth_white', 7.0)),
       'bob': ink('dl_skinwheat', 5.8, 'dl_hair', .4, ('dl_coral', 5.6), ('dl_denim', 3.0), ('dl_cloth_white', 7.0)),
       'man': ink('dl_skinchestnut', 6.0, 'dl_hair', .4, ('dl_mosswool', 7.0), ('dl_greystone', 5.0), ('dl_hair', 3.0)),
       'old': ink('dl_skinlight', 6.4, 'dl_hair', 8.8, ('dl_cloth_teal', 5.6), ('dl_greystone', 3.0), ('dl_hair', 3.0)),
       'boy': ink('dl_skinolive', 5.4, 'dl_hair', 3.4, ('dl_cloth_yellow', 6.0), ('dl_denim', 2.4), ('dl_paint_red', 4.4)),
       'server': ink('dl_skinwheat', 5.8, 'dl_hair', 1.4, ('dl_shirtblue', 5.0), ('dl_denim', 2.0), ('dl_hair', 1.0))}
#      no mouths: at six rows a mouth is a moustache. The eye has skin on all four sides
HEAD = {
    'mother': ['.rRRr.', 'rrrss.', 'rrses.', 'rrssss', 'rrsss.', 'rrmm..'],
    'red': ['.rRRr.', 'rrrss.', 'rrses.', 'rsssss', '.ssss.', '..mm..'],
    'bob': ['.rrrr.', 'rrrss.', 'rrses.', 'rrssss', 'rrsss.', '..mm..'],
    'man': ['.rrrr.', 'rrrss.', 'rrses.', 'rsssss', 'rssss.', '.rrrr.', '..mm..'],
    'old': ['.rRRr.', 'rrrss.', 'rrses.', 'rrssss', '.ssss.', '..mm..'],
    'boy': ['.rrrr.', 'rrrss.', 'rrses.', 'rsssss', '.ssss.']}
#      the near arm: the sleeve down to the elbow at the back of the waist, then the forearm across the front, or down into the pocket
BODY = {
    'fold': ['.caac.', '.aaccs', '.assss', '.cccc.'],
    'pocket': ['.caac.', '.aacc.', '.aacc.', '.cacc.']}
LEGS = {'stand': ['.tttt.', '.ttuu.', '.ttuu.', '.ttuu.', '.kkKK.'], 'step': ['.tttt.', '.ttuu.', 'tt..uu', 'tt..uu', 'kk..KK'],
        'skirt': ['.cccc.', '.cccc.', '.ttuu.', '.ttuu.', '.kkKK.'], 'skirtstep': ['.cccc.', '.cccc.', '.tt.uu', 'tt..uu', 'kk..KK']}


def shadow(T, x, foot, wide):
    """The low sun stands at the right: a long shadow over the grass to the left, toward us."""
    for r in range(1, 4):
        T.lift(box(x - 3 * r, foot + r, x - 3 * r + wide + 1, foot + r), -1.0)


def person(T, who, x, foot, arms, step):
    legs = LEGS[('skirt' if who == 'mother' else '' if step else 'stand') + ('step' if step else '')]
    T.sprite(HEAD[who] + BODY[arms] + legs, x, foot, WHO[who])
    if who == 'old':                                                      # a small bun
        T.sprite(['RR', 'Rr'], x - 1, foot - 12, WHO[who])
    if arms == 'pocket':
        T.dot(x + 2, foot - 4, *WHO[who]['a'])                            # the sleeve goes over the trousers' edge; the hand is inside
    shadow(T, x + 1, foot, 4)


# ---- the boy and his cone
#      by how much is left: 3 the whole scoop, 0 the last of the wafer, None nothing
CONE = {3: ['.ww.', 'wwwv', 'wwvv', '.oO.', '.oO.', '.O..'], 2: ['.ww.', 'wwvv', '.oO.', '.oO.', '.O..'], 1: ['.wv.', '.oO.', '.oO.', '.O..'], 0: ['.oO.', '.O..'], None: []}
CONES = {'w': ('dl_fencewhite', 9.0), 'v': ('dl_fencewhite', 7.6), 'o': ('dl_straw', 4.2), 'O': ('dl_straw', 3.0)}


def cone(T, x, foot, left):
    """Upright: a scoop four wide on a wafer two wide with its point on row `foot`."""
    T.sprite(CONE[left], x, foot, CONES)


BOYLEGS = {'stand': ['.tttt.', '.ss.s.', '.kk.k.'], 'step': ['.tttt.', 'ss..s.', 'kk..kk']}
SKYWARD = ['.rrr..', 'rrrsss', 'rrsses', 'rrssss', '.ssss.']
#       his near arm, from the left sole: a sleeve, s skin, m the far arm, and the leg behind a hand. low: the cone before the chest; up: over the counter; lick, bite: at the mouth;
#       open: the arm as in up, the fingers up; fore and aft: the two ends of a swing
HOLD = {'low': 'a2-5 a3-4 s4-3 s5-3 s6-3 s6-2', 'up': 'a2-5 a3-4 s4-4 s5-5 s6-6 s6-5', 'lick': 'a3-5 a2-4 s3-3 s4-3 s5-4 s5-3',
        'open': 'a2-5 a3-4 s4-4 s5-5 s6-5 s6-6',
        'bite': 'a2-5 a2-4 s3-3 s4-4 s5-4 s5-5', 'fore': 'a3-5 a2-4 s3-3 s4-3 s5-3 s5-4 m0-3 m0-2', 'aft': 'a3-5 a2-4 a1-4 s0-3 s1-2 m5-3 m5-4 m0-1 m1-1'}
WHERE = {'low': (6, -2), 'up': (6, -5), 'lick': (5, -3), 'bite': (4, -5)}                 # the cone's left column and its point


def boy(T, x, foot, face, hold, step, left, up=False):
    """face 1: to the right, -1: to the left."""
    C = {**WHO['boy'], 'o': ('dl_skinolive', 4.4)}
    L = Tones()
    ox, oy = 20, 30
    head = SKYWARD if up else HEAD['boy'][:4] + ['.ssso.'] if hold in ('lick', 'bite') and left is not None else HEAD['boy']
    L.sprite(head + ['.cccc.', '.cccc.', '.cccc.'] + BOYLEGS['step' if step else 'stand'], ox, oy, C)
    if hold in WHERE:
        cone(L, ox + WHERE[hold][0], oy + WHERE[hold][1], left)
    for q in HOLD[hold].split():
        k = q.rindex('-')
        L.dot(ox + int(q[1:k]), oy + int(q[k:]), *C[q[0]])
    ys, xs = np.nonzero(L.step >= 0)
    for yy, xx in zip(ys, xs):
        T.dot(x + (xx - ox if face > 0 else 5 - (xx - ox)), foot + yy - oy, L.names[L.name[yy, xx]], L.step[yy, xx])


def stall(T, p, u):
    W = 'dl_friedgold'
    T.put(box(53, 33 - u, 63, 54 - u), W, whole(4.4 - .8 * (XX % 3 == 2), 2))
    T.put(box(54, 34 - u, 63, 45 - u), 'dl_dog', 1.2)
    T.put(box(51, 31 - u, 63, 31 - u), 'dl_cloth_teal', 5.4)              # the flap, propped up over the window
    T.put(box(51, 32 - u, 63, 32 - u), 'dl_cloth_teal', 3.6)
    server(T, p, u)
    T.put(box(53, 46 - u, 63, 46 - u), W, 7.0)
    T.put(box(53, 47 - u, 63, 47 - u), W, 2.6)
    T.put(box(55, 48 - u, 61, 54 - u), 'dl_cedar', 1.0)                   # a dark board with a drawn cone
    T.sprite(['.www.', 'wwwww', 'wwwww', '.ooo.', '..o..'], 56, 53 - u, {**CONES, 'o': ('dl_straw', 6.4)})


def server(T, p, u):
    C = {**WHO['server'], 'q': ('dl_cloth_teal', 6.4), 'Q': ('dl_cloth_teal', 5.0)}
    lean = 2 * (p == 29)
    T.sprite(['.qqqq.', 'QQqqqq', 'rrses.', 'rrssss', '.ssss.', '..mm..', '.cwwc.', '.cwwc.', '.cwww.', '.cwww.'], 57 - lean, 45 - u, C, flip=True)
    if lean:                                                              # a new cone comes over the counter
        cone(T, 50, 46 - u, 3)
        path = 'a58,42 a57,43 a56,44 s55,44 s54,44 s53,44 s53,45'
    else:                                                                 # the near arm rests on the counter
        path = 'a60,42 a60,43 a60,44 a59,45 s58,45 s57,45 s57,44'
    for q in path.split():
        x, y = map(int, q[1:].split(','))
        T.dot(x, y - u, *C[q[0]])


# the near arms on the pixels they are drawn on: shoulder, elbow, hand, in columns and rows; every pose of one person has one length
ARMS = {'line': (6.4, {'fold': ((2.5, 0), (1, 2), (4.8, 1.8)), 'pocket': ((2.5, 0), (1, 2), (2.7, 5.5))}),
        'boy': (4.8, {'low': ((2, -5), (4, -3), (6, -2.7)), 'up': ((2, -5), (4, -4), (6, -5.7)), 'lick': ((3, -5), (2.5, -3), (5, -3.7)),
                      'open': ((2, -5), (4, -4), (6, -5.7)), 'bite': ((2, -5), (3, -3), (5, -4.7)), 'fore': ((3, -5), (2.5, -3), (5, -3.7)),
                      'aft': ((3, -5), (0.4, -3.4), (1, -2))}),
        'server': (5.4, {'rest': ((60, 42), (60, 44.7), (57, 44.6)), 'reach': ((58, 42), (56, 44), (53.3, 44.3))})}
for _who, (_long, _poses) in ARMS.items():
    for _pose, (_a, _b, _c) in _poses.items():
        if abs(np.hypot(_a[0] - _b[0], _a[1] - _b[1]) + np.hypot(_b[0] - _c[0], _b[1] - _c[1]) - _long) > .4:
            raise ValueError(f'the arm of {_who} has another length in pose {_pose}')


# ---- the story, pose by pose
#      pose: (column, row of the feet, facing, what his near arm does, stepping)
BOY = {0: (43, 54, 1, 'up', 0), 2: (46, 57, -1, 'low', 0), 3: (43, 61, -1, 'low', 1), 4: (38, 63, -1, 'low', 0), 5: (33, 63, -1, 'low', 1), 6: (28, 63, -1, 'low', 0), 7: (24, 63, -1, 'low', 1), 8: (20, 63, -1, 'low', 0),
       9: (16, 63, -1, 'low', 1), 10: (12, 61, -1, 'low', 0), 11: (8, 59, -1, 'low', 1), 12: (4, 57, -1, 'low', 0), 13: (0, 56, 1, 'low', 0), 16: (0, 56, 1, 'lick', 0), 17: (0, 56, 1, 'low', 0), 18: (0, 56, 1, 'lick', 0), 19: (0, 56, 1, 'bite', 0),
       21: (3, 58, 1, 'aft', 1), 22: (9, 61, 1, 'fore', 0), 23: (16, 63, 1, 'aft', 1), 24: (23, 63, 1, 'fore', 0), 25: (30, 63, 1, 'aft', 1), 26: (37, 61, 1, 'fore', 0), 27: (42, 57, 1, 'aft', 1), 28: (43, 54, 1, 'open', 0), 30: (43, 54, 1, 'up', 0)}
LOOKUP = (13, 14, 15, 17)
#      how far the last cow stretches its neck, and its tongue
REACH = {0: 0, 13: 2, 14: 4, 15: 6, 20: 4, 21: 2, 22: 0}
TONGUE = {0: 0, 15: 1, 16: 2, 17: 3, 19: 1, 20: 0}
NOSE = {0: (20, 21), 1: (19, 20), 2: (20, 21), 3: (19, 20), 4: (20, 21)}   # the poses in which each cow licks its own nose
LEFT = {0: 3, 16: 2, 18: 1, 19: 0, 20: None, 30: 3}                    # how much of the cone is left
QUEUE = (('mother', 36, 'fold'), ('red', 29, 'pocket'), ('bob', 22, 'fold'), ('man', 15, 'fold'), ('old', 8, 'pocket'))


#      the timetable: when each cow's head turns on to the next view, when each cow steps up and back, when each person does
TURNS = 'RrFlLlFrR'
WHEN = ((9, 10, 11, 12, 22, 23, 24, 28), (7, 8, 12, 13, 21, 22, 23, 27), (4, 8, 9, 11, 20, 23, 25, 28), (5, 6, 7, 12, 21, 25, 26, 27), (4, 5, 8, 9, 21, 23, 26, 28))
COWGO = ((14, 12, 8, 7, 4), (21, 22, 25, 27, 28))
GO = ((4, 5, 8, 9, 11), (26, 26, 24, 24, 22))


def ahead(p, go, back, by):
    """How far somebody has moved up: a step in two halves that starts at pose go, and the step back that starts at pose back."""
    return {0: 0, 1: by // 2}.get(p - go, by if go < p < back else {0: by // 2}.get(p - back, 0))


def views(p):
    """The view of every cow's head: from the right to the left behind the cone, and back again behind the boy."""
    return ['l' if i == 0 and 12 <= p < 22 else TURNS[sum(p >= q for q in WHEN[i])] for i in range(5)]


def scene(p, art):
    p = p % BEATS
    u = UP[art]
    T = Tones()
    backdrop(T, art)
    at = [c + STEP * (COWGO[0][i] <= p < COWGO[1][i]) for i, (c, _) in enumerate(COWS)]
    V = views(p)
    for i in range(4, -1, -1):
        cow(T, i, at[i], u)
    ground(T, u)
    fence(T, u)
    for i in range(4, -1, -1):
        cowhead(T, i, at[i], V[i], u, at_pose(REACH, p) if i == 0 else 0, at_pose(TONGUE, p) if i == 0 else 0, p in NOSE[i])
    stall(T, p, u)
    for i, (who, x, arms) in enumerate(QUEUE):
        a = ahead(p, GO[0][i], GO[1][i], 5)
        person(T, who, x + a, FEET - u, arms, p in (GO[0][i], GO[1][i]))
    x, foot, face, hold, step = at_pose(BOY, p)
    boy(T, x, foot - u, face, hold, step, at_pose(LEFT, p), p in LOOKUP)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the other queue')


if __name__ == '__main__':
    skies = {'the trees behind the pasture': [(y, pk.shade('dl_lowpasture', s)) for y, s in ((0, .2), (24, .6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
