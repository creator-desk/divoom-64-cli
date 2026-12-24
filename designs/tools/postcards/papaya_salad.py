"""papaya-salad: a customer keeps asking for one more chilli with one finger, and then turns slowly red; One More Chilli, for the Thailand series, 14 April 2029, on a 64x64 LED panel.

The picture. A roadside stall in Udon Thani at white-hot noon, seen across its wooden counter from the deep shade of a palm roof. At the left the wall is open to a pale sky, trees, a field and the grey strip of the road. A cook in turquoise, black hair in a high round bun, stands in profile behind a tall clay mortar and works a wooden pestle with one hand while the other holds the rim. Opposite, before a wall of dark plum boards, a man with glasses and a cream shirt looks at her. Between them hang, in turn, a red chilli and one finger. On the counter: sticky rice in a woven basket, a bowl of red chillies, a heap of pale green shreds and the green papaya they come from, half peeled.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cook holds up a chilli: enough? He puts up one finger. In it goes; thump, thump, and half a tomato and a wedge of lime hop out of the mortar and fall back into it. She holds up the next one. He takes a moment, and up comes the finger. In it goes. He tastes one forkful straight from the mortar, nods, smiles, very proud. Then the red climbs: the collar and the cheeks, the whole face, the ears; his glasses mist over, and he sits very still. Without a word she leaves the pestle leaning on the rim and holds something else up in just the same way: a lump of sticky rice. One finger, please. She leans over and gives it to him.

How the loop closes. He eats the rice, and the colour goes down by the steps it came up, the ears first; the glasses clear. The cook takes another chilli from the bowl and holds it up. His hand begins to rise, and in frame 0 the finger is there again. The fork lies on the counter whenever he does not hold it.

The face. Clock and date stand on the calm underside of the roof in the light text pair, 10.1:1 and 8.2:1 at their lowest. Everything else, light and people, lies from row 28 down. The art version stands ten rows higher under a higher eave and shows more of the sky, a bunch of long beans on a peg, a shelf with two bowls, and the front of the counter.

Facts, each from a page that was read. Wikipedia on green papaya salad: the shreds are pounded with chilli, lime, small tomatoes and long beans; customers often ask the cook to adjust it to their taste; it is eaten with sticky rice and raw vegetables. The Food Network's recipe: chillies and garlic are pounded first, then the papaya, beans, lime, and the tomato near the end; the pestle pounds while a spoon scrapes the sides and turns the shreds; sticky rice goes with it. The reference site cooksinfo.com: the clay mortar is the tall one, from the northeast of Thailand, and has a wooden pestle; a bird's eye chilli is usually up to 1.5 cm long, some kinds longer. The shop importfood.com, on a mortar of this shape made of plastic: 8 inches high, 7.5 wide, the pestle 11 inches long.

Sizes. The cook's head is 9 px from chin to hair, the bun apart, which makes about 43 px to the metre. At that scale the mortar's 0.20 m come to 8.7 px, drawn 10 high with its foot; its 0.19 m width to 8.2, drawn 10; the pestle's 0.28 m to 12, drawn 12. Both people show 21 to 24 px above the counter. All arms are 12.4 px from shoulder to hand.

Where it departs from them. A chilli of 1.5 cm would be less than one pixel; it is drawn 5 px long, because the story hangs on it. The lump of rice is 4 px wide, about twice life size. The second chilli goes in after the papaya, as a customer's wish does, not at the start. The spoon that turns the shreds is left out, because the cook's other hand holds the chilli and the rice. Nobody goes red, or pale again, in a few seconds. Stall, clothes and people are our own and copy no real ones, and nothing carries any writing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'papaya-salad'
FRAMES, SPEED = 48, 200
META = {"title": "One More Chilli", "category": "creative",
        "description": "Hot white noon in Udon Thani, deep shade under a palm roof. Thump, thump: green papaya, lime and tomato hop in a tall clay mortar. The cook holds up a chilli and looks at her customer. One finger: one more. And again, one more. He tastes a forkful, nods, very proud, and then the red climbs slowly to his ears. Without a word she holds up something else. "
                       "#papayasalad #thailand #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_palmroof': pk.make_ramp(['#241C28', '#4C3A36', '#7E6248', '#B09262', '#DEC68E', '#FAEEC6']),
    'th_awningshade': pk.make_ramp(['#1A1430', '#3A2A46', '#6A4C5E', '#A6807A', '#DEBC9A', '#FDF0D0']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_middayhot': pk.make_ramp(['#10509C', '#2482C6', '#5CB0DE', '#A0D6E8', '#DAEEEA', '#FFFDF2']),
    'th_splash': pk.make_ramp(['#1E6494', '#3E9ABE', '#7CC8D6', '#B6E6E4', '#E2F8F0', '#FFFFFC']),
    'th_coconutrice': pk.make_ramp(['#5E5468', '#948A92', '#C6BCB2', '#E8E0CE', '#FAF6E6', '#FFFFFA']),
    'th_kitepaper': pk.make_ramp(['#6A5048', '#A48264', '#D6B888', '#F2DEB2', '#FDF2D8', '#FFFEF6']),
    'th_dryfield': pk.make_ramp(['#3E2C32', '#74563E', '#AE8850', '#D8B870', '#F2DDA4', '#FFF8DC']),
    'th_yardnoon': pk.make_ramp(['#503C46', '#8A6C60', '#C09E80', '#E4CAA4', '#F8EACA', '#FFFDF0']),
    'th_teakshade': pk.make_ramp(['#1C121E', '#40262A', '#6E4236', '#A26C4A', '#D8A876', '#FAE2B6']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_leafmorning': pk.make_ramp(['#1C4234', '#42703C', '#82A048', '#C2CA6E', '#F2E8A4', '#FFFBDE']),
    'th_noodleboat': pk.make_ramp(['#1A1220', '#422428', '#74402E', '#AE7244', '#E2B274', '#FCEBC0']),
    'th_papayashred': pk.make_ramp(['#3E6A48', '#74A066', '#AACA8C', '#D2E4B2', '#F0F6DA', '#FFFFF4']),
    'th_mortarclay': pk.make_ramp(['#2C1820', '#5C3230', '#965642', '#C88660', '#EEBE92', '#FFECCE']),
    'th_birdchilli': pk.make_ramp(['#4C0C20', '#96142A', '#DC2C2C', '#FA6844', '#FFB08A', '#FFECDA']),
    'th_gymcanvas': pk.make_ramp(['#18243E', '#344A68', '#60799A', '#96AABA', '#CCD6D2', '#F8F8EC']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_skinwarm': pk.make_ramp(['#3E202E', '#7E463C', '#C07256', '#EAA07A', '#FACCAA', '#FFF0DC']),
    'th_skinflush': pk.make_ramp(['#461E2E', '#8C403E', '#CA6856', '#EE9478', '#FCC0A4', '#FFECDC']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('th_middayhot', 'th_leafmorning',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing. Pixels and sprites are given in the rows of the face; the art version stands LIFT rows higher."""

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
        x, y = int(round(x)), int(round(y)) - LIFT[0]
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan, in the rows of the face; the art version stands UP rows higher, with a higher roof and the front of the counter
UP = {True: 10, False: 0}
LIFT = [0]
EAVE = {True: 20, False: 28}                                                  # first row of the light outside
TOP, EDGE = 52, 60                                                            # the counter: first row of its top, and of its front


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included, in the rows of the face."""
    r = YY + LIFT[0]
    return (XX >= x0) & (XX <= x1) & (r >= y0) & (r <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the stall
def outside(T):
    """The hot white noon past the open side of the stall: sky, a far line of trees, a field, the pale verge of the road."""
    r = YY + LIFT[0]
    side = XX < WALL
    T.put(side, 'th_middayhot', whole(np.interp(r, (16, 36), (7.4, 9.0)), 2))
    crown = 38 - np.array([1, 2, 3, 3, 2, 1, 1, 2, 4, 5, 5, 4, 2, 1, 0, 1, 2, 3, 3, 2, 1, 1, 0, 0])[np.clip(XX, 0, 23).astype(int)]
    T.put(side & (r >= crown), 'th_leafmorning', 5.0)
    T.put(side & (r >= crown + 2), 'th_leafmorning', 4.0)
    T.put(side & (r >= 41), 'th_leafmorning', 6.4)
    T.put(side & (r >= 44), 'th_yardnoon', 7.6)
    T.put(side & (r >= 46), 'th_gymcanvas', 6.6)                                  # the road
    T.put(side & (r >= 50), 'th_yardnoon', 7.0)


WALL = 25                                                                     # the first column of the board wall


def wall(T, art):
    """Boards in deep shade behind the counter, unlike in width."""
    r = YY + LIFT[0]
    s = np.interp(r, (16, 30, 52), (1.8, 2.3, 2.9))
    T.put(XX >= WALL, 'th_awningshade', whole(s, 2))
    for x in (32, 38, 45, 52, 60):
        T.put(box(x, 10, x, TOP), 'th_awningshade', whole(s - .5, 2))
    T.put(box(WALL - 1, 10, WALL - 1, TOP), 'th_palmroof', 3.0)                  # the post at the end of the wall
    T.put(box(WALL, 10, WALL, TOP), 'th_palmroof', 1.4)

    if art:                                                                   # long beans over a peg, and a board with two bowls
        T.put(box(50, 27, 63, 27), 'th_teakshade', 4.4)
        T.sprite(['pppppp.', 'yyyyyyy', '.yyYyy.'], 53, 26, dict(p=('th_awningpink', 3.0), y=('th_showergold', 3.4), Y=('th_showergold', 4.4)))
        T.dot(34, 22, 'th_palmroof', 6.0)
        for x, y0, y1, s in ((32, 25, 31, 3.0), (33, 23, 33, 4.0), (34, 23, 30, 3.0), (35, 23, 34, 4.0), (36, 25, 32, 3.0)):
            for y in range(y0, y1 + 1):
                T.dot(x, y, 'th_awninglime', s)


FRINGE = (0, 1, 1, 0, 2, 1, 0, 1, 2, 2, 1, 0, 1, 1, 2, 0, 1, 2, 1, 0, 0, 1)


def roof(T, art):
    """The underside of a palm-leaf roof: calm courses of old leaf, close in tone, and a ragged hem against the light."""
    r = YY + LIFT[0]
    s = np.interp(YY, (0, 12, 25, 31, 37), (1.0, 1.4, 2.0, 2.6, 3.4))
    e = EAVE[art]
    T.put(r < e, 'th_palmroof', whole(s, 4))
    T.put((r < e) & (np.mod(r + np.floor(XX / 9) * 2, 6) == 3) & (np.mod(XX + r * 7, 13) < 8), 'th_palmroof', whole(s - .25, 4))
    for x in range(N):
        n = FRINGE[x % 22] if x < WALL else FRINGE[(x * 5) % 22] // 2
        for k in range(n + 1):
            T.dot(x, e + k, 'th_palmroof', 2.4 + .4 * (k == 0))


def counter(T):
    r = YY + LIFT[0]
    T.put(box(0, TOP, 63, EDGE - 1), 'th_raftwood', whole(np.interp(r, (TOP, EDGE), (5.0, 6.0)), 2))
    T.put(box(0, TOP + 3, 63, TOP + 3), 'th_raftwood', 4.6)                     # the joint between two boards
    T.put(box(0, EDGE, 63, EDGE), 'th_raftwood', 7.2)
    T.put(box(0, EDGE + 1, 63, 80), 'th_noodleboat', 2.4)
    T.put(box(0, EDGE + 1, 63, EDGE + 1), 'th_noodleboat', 1.4)
    for x in (9, 24, 35, 51):
        T.put(box(x, EDGE + 1, x, 80), 'th_noodleboat', 1.4)
    T.put(box(0, 71, 63, 80), 'th_yardnoon', 2.6)


# ---- what stands on the counter
CLAY = dict(R=('th_mortarclay', 6.6), i=('th_mortarclay', .8), C=('th_mortarclay', 5.8), c=('th_mortarclay', 4.8), d=('th_mortarclay', 3.4), D=('th_mortarclay', 2.6))
MX = 23                                                                       # the mortar's first column
RIM = 47


def mortar_back(T):
    T.sprite(['.dddddddd.', 'diiiiiiiid'], MX, RIM, CLAY)
    T.sprite(['.g.G.gg.', 'gGggGgGg'], MX + 1, RIM, dict(g=('th_papayashred', 4.6), G=('th_papayashred', 6.4)))


def mortar_front(T):
    T.sprite(['RRRRRRRRRd', 'cCCcccccdd', '.cCcccccd.', '.cCcccccd.', '.cCccccdd.', '..cCcccd..', '..cCccdd..', '..cccccd..', '.DDDDDDDD.'], MX, RIM + 9, CLAY)


def pestle(T, up):
    """A wooden rod with a thicker lower end, 12 px long; its foot is out of sight in the mortar. up None: let go, it leans on the right of the rim."""
    if up is None:
        for k in range(11):
            for i in range(2):
                T.dot(33 - (k + 1) // 2 + i, 42 + k, 'th_teakshade', (8.0, 5.8)[i])
        return
    top = 41 - up
    for y in range(top, top + 12):
        w = 2 if y < top + 8 else 3
        for i in range(w):
            T.dot(27 + i, y, 'th_teakshade', (8.0, 6.4, 5.4)[i])


def chilli(T, x, y, way=0):
    """One small red chilli, curved, with a green stalk at its upper end; (x, y) is the end of the stalk."""
    rows = (['....r', '...Rr', '.RRr.', 'grr..'], ['.g', 'Rr', 'Rr', '.r'])[way]
    T.sprite(rows, x, y + way * 3, RED_POD)


RED_POD = dict(r=('th_birdchilli', 4.2), R=('th_birdchilli', 5.8), g=('th_awninglime', 3.6))
BOWL = ['...Rg...gr..', '.rRr.RRrrRg.', 'gRdRrrddRrrd', 'xxxxxxxxxxxx', '.XxxxxxxxxX.', '..XXxxxxXX..', '....XXXX....']


def things(T, p):
    if not 15 <= p <= 18:                                                     # the customer's fork, lying ready
        T.sprite(['FFFffff'], 43, 54, dict(F=('th_railshine', 8.6), f=('th_railshine', 6.8)))
    T.sprite(['...DDDD...'], 12, 60, CLAY)
    T.sprite(BOWL, 11, 60, dict(r=('th_birdchilli', 4.0), R=('th_birdchilli', 5.6), d=('th_birdchilli', 2.4), g=('th_awninglime', 3.6), x=('th_awningsky', 6.4), X=('th_awningsky', 4.6)))
    # the woven basket of sticky rice
    T.sprite(['..wWww...', 'rwWwwwwr.', 'yrrrrrro.', 'yYyyYyoo.', 'rrrrrroo.', 'yyYyyyoo.', '.rrrroo..', '.oo..oo..'], 1, 60,
             dict(w=('th_coconutrice', 6.0), W=('th_coconutrice', 7.4), y=('th_dryfield', 4.8), Y=('th_dryfield', 5.8), r=('th_dryfield', 3.8), o=('th_dryfield', 2.4)))
    # a green papaya, and a heap of its shreds
    T.sprite(['...PPPPgggg....', '.PPPPPPgGGgggg.', 'PPpPPPPPgggggggs', 'pPPpPPPPgggggggs', '.pppPPppggggdd.', '...ppppddddd...'], 47, 60,
             dict(g=('th_awninglime', 3.4), G=('th_awninglime', 4.6), d=('th_awninglime', 2.2), s=('th_palmroof', 3.0), P=('th_papayashred', 6.0), p=('th_papayashred', 4.6)))
    T.sprite(['....ww..w...', '..wwgwwgww..', '.wggwwggwwg.', 'wwwwggwwwggw', 'g.wggwwwgw.g'], 35, 60, dict(w=('th_papayashred', 6.8), g=('th_papayashred', 5.0)))


# ---- arms: two bones of one length, two pixels thick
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


BONE = 6.2


def arm(T, who, a, c, side, far=0):
    """An arm from shoulder a to hand c: a short sleeve over most of the upper arm, elbow, forearm. far: so many steps darker."""
    C, b = WHO[who], elbow(a, c, BONE, side)
    ramp, s = C['s']
    skin, dark = (ramp, s + .4 - far), (ramp, s - .8 - far)
    limb(T, b, c, skin, dark)
    end = (a[0] + .75 * (b[0] - a[0]), a[1] + .75 * (b[1] - a[1]))
    limb(T, end, b, skin, dark)
    name, s = C['c']
    limb(T, a, end, (name, s + .8 - far), (name, s - .6 - far))


HANDS = {'fist': ['SSs', 'Sss', 'sso'], 'flat': ['SSSs', 'osso'], 'pinch': ['.Ss', 'SSs', 'sso'], 'finger': ['..S', '..S', 'SsS', 'sSS', 'ssS', 'oso'], 'hold': ['..WWw.', 'SSWWWw', 'SssSWw', 'sso...']}


def hand(T, who, x, y, kind, far=0):
    """A hand by itself, its last row on y; hold: thumb and finger round a lump of sticky rice."""
    ramp, s = WHO[who]['s']
    T.sprite(HANDS[kind], x, y, dict(S=(ramp, s + 1.0 - far), s=(ramp, s + .4 - far), o=(ramp, s - .8 - far), W=('th_coconutrice', 8.4), w=('th_coconutrice', 6.4)))


# ---- the people. h hair, H its light, s skin, S lit, n nose, m mouth, e eye, k ear, c shirt, C lit, d shade
def ink(ramp, skin, shirt, tone):
    return dict(s=(ramp, skin), S=(ramp, skin + .6), n=(ramp, skin + .5), m=(ramp, skin - .8), z=(ramp, skin - 1.6), k=(ramp, skin - .4), e=('th_hair', 0), h=('th_hair', .4), H=('th_hair', 1.8),
                c=(shirt, tone), C=(shirt, tone + .8), d=(shirt, tone - 1.0), D=(shirt, tone - 2.0))


WHO = {'cook': ink('th_skinbrown', 5.4, 'th_parasolteal', 4.6), 'man': ink('th_skinfair', 6.2, 'th_kitepaper', 6.8)}
WHO['cook'].update(p=('th_awningpink', 5.0))
COOK = ['.hhh......',
        'hhHHh.....',
        'hhhhp.....',
        '.hhphhhh..',
        '..hhhhHHh.',
        '.hhhhhhHH.',
        '.hhhhssSS.',
        '.hhksssSS.',
        '.hhkssseS.',
        '..hsssssSn',
        '...sssmmS.',
        '...ssssSS.']

# what she does, by pose: how far she leans, the pestle's height, where the near hand is
LEAN = {0: 0, 24: 1, 25: 3, 26: 4, 27: 2, 28: 0}
PESTLE = {0: 0, 3: 3, 4: 0, 5: 3, 6: 0, 13: 3, 14: 0, 22: None, 28: 0}         # None: her far hand is on the rim instead
NEAR = {0: 'chilli', 2: 'drop', 3: 'rim', 7: 'bowl', 8: 'chilli', 12: 'drop', 13: 'rim', 22: 'basket', 23: 'rice', 26: 'give', 27: 'counter', 29: 'bowl', 30: 'chilli'}
SPOT = {'chilli': (23, 38), 'drop': (22, 40), 'rim': (21, 47), 'bowl': (16, 53), 'basket': (7, 52), 'rice': (23, 39), 'give': (27, 38), 'counter': (11, 51)}


def far_hand(p):
    """Where her far hand is drawn: round the pestle, or on the near rim of the mortar while she holds out the rice."""
    up = at_pose(PESTLE, p)
    return (22, 48) if up is None else (26, 44 - up)


def cook_body(T, p):
    lean, C = at_pose(LEAN, p), WHO['cook']
    x, y = far_hand(p)
    arm(T, 'cook', (16.5 + lean - 2 * (x < 26), 42), (x, y - 1), 1, .8)
    rows = ['..cccccc..', '.cccccccC.', 'dccccccccC', 'dccccccccC', 'dccccccccC', 'dccccccccC', '.dcccccccC', '.dccccccC.', '.dccccccC.', '.dccccccC.', '.dccccccC.', '.dccccccC.', '.dccccccC.']
    for j, row in enumerate(rows):
        T.sprite([row], 8 + round(lean * (1 - j / 12)), 40 + j, C)
    T.sprite(COOK if p < 23 or p > 28 else COOK[:9] + ['..hssmssSn'] + COOK[10:], 9 + lean, 39, C)


def cook_arm(T, p):
    how, lean = at_pose(NEAR, p), at_pose(LEAN, p)
    x, y = SPOT[how]
    if how == 'rice':
        x, y = x + (lean + 1) // 2, y - (lean + 1) // 2
    if how == 'chilli':
        chilli(T, x + 2, y - 2)
    if how == 'drop':
        chilli(T, x + 2, y + 3, 1)
    arm(T, 'cook', (12.5 + lean, 42), (x, y), 1)
    hand(T, 'cook', x, y + 1, {'chilli': 'pinch', 'drop': 'flat', 'rice': 'hold', 'give': 'hold'}.get(how, 'fist'))


# ---- the customer
MAN = ['..hhhhhhh..',
       '.hhHHHhhhh.',
       '.hhhhhhhhh.',
       '.hhssssshh.',
       '.sbbbsbbbs.',
       'kr123r123rk',
       'kauBBnBBuak',
       '.aassnssaa.',
       '.aasmmmsaa.',
       '..sssssss..']
MOUTH = {'calm': ('.aassnssaa.', '.aasmmmsaa.'), 'smile': ('.aaqsnsqaa.', '.aasmmmsaa.'), 'tight': ('.aassnssaa.', '.aassmmsaa.')}
RED = {0: 0, 19: 1, 20: 2, 21: 3, 22: 4, 27: 3, 28: 2, 29: 1, 30: 0}
MIST = {0: 0, 22: 1, 23: 2, 27: 1, 28: 0}
LOOK = {0: 1, 18: 2, 30: 1}
FACE = {0: 'calm', 18: 'smile', 20: 'calm', 21: 'tight', 28: 'calm'}
FLUSH = ('th_skinfair', 'th_skinwarm', 'th_skinflush')
ARM = {0: 'finger', 3: 'low', 4: 'rest', 9: 'low', 10: 'finger', 12: 'low', 13: 'rest', 15: 'dip', 16: 'lift', 17: 'eat', 18: 'low', 19: 'rest', 24: 'low', 25: 'finger', 26: 'take', 27: 'bite', 28: 'rest', 31: 'low'}
PLACE = {'finger': (39, 39), 'low': (38, 45), 'rest': (40, 52), 'dip': (35, 43), 'lift': (36, 41), 'eat': (41, 40), 'take': (34, 38), 'bite': (42, 40)}


def man_body(T, p):
    C = dict(WHO['man'])
    arm(T, 'man', (56, 42), (57, 51), -1, .4)
    rows = ['...wwwvvvwww...', '.wwwwwCvCwwwwd.'] + ['wwwwwwwCwwwwwwd'] * 3 + ['wwwwwwwDwwwwwwd'] + ['.wwwwwwCwwwwwd.'] * 2 + ['.wwwwwwDwwwwwd.'] + ['.wwwwwwCwwwwwd.'] * 4
    red, mist, look = at_pose(RED, p), at_pose(MIST, p), at_pose(LOOK, p)
    C['v'], C['w'] = (FLUSH[min(2, red)], 5.8), C['c']
    T.sprite(rows, 43, 52, C)
    tone = C['s'][1]
    C['a'] = (FLUSH[(0, 1, 2, 2, 2)[red]], tone)
    C['k'] = (FLUSH[(0, 0, 0, 1, 2)[red]], tone - .4)
    for ch in 'sSn':
        C[ch] = (FLUSH[(0, 0, 1, 1, 1)[red]], C[ch][1])
    C['m'] = (FLUSH[(0, 0, 1, 1, 1)[red]], tone - 1.0)
    C['q'] = (C['s'][0], tone - .5)
    C['b'], C['B'] = ('th_railshine', 3.4), ('th_railshine', (5.4, 6.8, 7.8)[mist])       # the mist is one even film over the whole lens
    C['u'] = ('th_railshine', (5.4, 6.2, 7.0)[mist])
    C['r'] = ('th_railshine', 4.4)
    for i in '123':
        C[i] = ('th_railshine', (0, 6.8, 7.8)[mist] - (mist == 1 and int(i) == look)) if mist else ('th_hair', 0) if int(i) == look else (C['s'][0], tone + 1.0)
    rows = list(MAN)
    rows[7:9] = MOUTH[at_pose(FACE, p)]
    T.sprite(rows, 45 - (p == 27), 39 + (p == 18), C)
    hand(T, 'man', 56, 52, 'flat', .2)


def man_arm(T, p):
    how = at_pose(ARM, p)
    x, y = PLACE[how]
    a = (45, 42)
    arm(T, 'man', a, (x, y), -1)
    if how in ('dip', 'lift', 'eat'):
        way = {'dip': ((-1, 1), (-2, 2), (-3, 3), (-4, 4)), 'lift': ((-1, 0), (-2, 1), (-3, 1), (-4, 2)), 'eat': ((2, -1), (3, -1), (4, -1), (5, -2), (6, -2))}[how]
        for dx, dy in way:
            T.dot(x + dx, y + dy, 'th_railshine', 7.4)
        if how != 'dip':
            fx, fy = x + way[-1][0], y + way[-1][1]
            for dx, dy, s in ((0, 0, 7), (-1, 0, 6), (-1, 1, 5), (0, 1, 6)):
                T.dot(fx + dx, fy + dy, 'th_papayashred', s)
    hand(T, 'man', x - 1, y + 1, 'finger' if how == 'finger' else 'flat' if how == 'rest' else 'hold' if how == 'bite' else 'fist')


# ---- what hops out of the mortar on the beat and falls back into it: (first pose): places by pose
HOPS = (('tomato', {4: (31, 44), 5: (34, 41), 6: (32, 44)}), ('lime', {5: (31, 43), 6: (31, 39), 7: (31, 44)}), ('lime', {14: (31, 40)}), ('tomato', {14: (33, 44)}))
BITS = {'tomato': (['.RR', 'rRR', 'rr.'], dict(r=('th_parasolred', 4.2), R=('th_parasolred', 6.0))),
        'lime': (['Gg', 'pG'], dict(G=('th_awninglime', 4.6), g=('th_awninglime', 3.4), p=('th_papayashred', 8.0)))}


def hops(T, p):
    for what, way in HOPS:
        if p in way:
            rows, C = BITS[what]
            T.sprite(rows, way[p][0], way[p][1], C)


def scene(p, art):
    p %= BEATS
    LIFT[0] = UP[art]
    T = Tones()
    outside(T)
    wall(T, art)
    roof(T, art)
    man_body(T, p)
    cook_body(T, p)
    counter(T)
    mortar_back(T)
    pestle(T, at_pose(PESTLE, p))
    hops(T, p)
    mortar_front(T)
    hand(T, 'cook', *far_hand(p), 'fist', .4)
    things(T, p)
    man_arm(T, p)
    cook_arm(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'one more chilli')


if __name__ == '__main__':
    walls = {'the roof': [(y, pk.shade('th_palmroof', s)) for y, s in ((0, 1.0), (12, 1.4), (25, 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
