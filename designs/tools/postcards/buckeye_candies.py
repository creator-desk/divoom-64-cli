"""buckeye-candies: two hands dip balls of peanut butter in melted chocolate on a rainy night, and the last gap in the tray never closes, because a small hand comes up over the table's edge; Buckeyes, for the Ohio series, 8 March 2029, on a 64x64 LED panel.

The picture. We look down on a green kitchen table from the place of the one who works. On it stand a tray lined with paper, with rows of candies, a blue bowl of dark glossy chocolate and a few peanuts in their shells. A right hand comes in from the lower right corner with a toothpick, a left hand from the lower left, both out of rolled mustard sleeves. Behind the table are a wall in lamplight, a window sill and a dark window with drops running down it, a blue-green curtain drawn to the side. The candies are staggered and turned, one is dipped only half, one still has its toothpick.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). There is one gap in the tray. The hand dips a ball, leaves the pale round on top, lets the last chocolate run back and sets it down: the tray is full. Fair hair with a tie at the side, then a brow, two eyes and a nose come up behind the table, and a small hand that feels to and fro at the tray's rim, one candy too short. The big hand stops over the bowl. The other one comes in and pushes the new candy to the small one with a finger. It is held up beside two eyes shut with joy and goes down behind the table; the eyes look once more, then they go too.

How the loop closes. The candy that was set in the gap is the one that goes, so the gap is there again, in the same place. The hand with the toothpick has gone out of the picture to the right and comes back with the next bare ball, which is dipped for the gap.

The face. Clock and date stand on the plain dark pane in the light text pair, and nothing changes at columns 10-54 above row 28: the rain runs beside them only. The art version moves everything up by eight rows, hangs the lamp over the table, lets the rain run over the whole pane and shows a fourth row and more peanuts. The tray then holds twelve, on the face nine are seen.

Facts, each from a page that was read. America's Test Kitchen: peanut butter, butter, confectioners' sugar, vanilla and salt, rolled into balls of 1 1/4 inches, frozen for about 30 minutes until firm, dipped one at a time with a toothpick with the top quarter left bare, set on a rimmed baking sheet lined with parchment, chilled for about an hour; about 40 candies. Once Upon a Chef: the toothpick goes into the top, a circle of peanut butter stays visible, the hole is smoothed with the little finger after chilling; they look like the nut of Ohio's state tree. Wikibooks: balls of 1 inch, a small round left bare at the top, named for their likeness to the nut. The Forest Service's silvics manual: the ripe seed is dark chocolate to chestnut brown, smooth and shiny, with a large light hilum, so that it looks like an eye. The Ohio State University's museum of biological diversity: the seeds resemble a buck's eyes, and the name passed to the tree. WebstaurantStore: a quarter sheet pan is 9.5 by 13 inches. Healthline, after NASA's tables: hands are 3.1 to 3.5 inches broad on average; after a federal survey, 2.0 to 2.7 inches at the age of six.

Sizes. The scale is that of the grown-up's hands: about 12 px across the palm for 8.4 cm, 1.4 px to the centimetre. The tray, 31 px, is then a quarter sheet pan, 22 cm wide, seen at a slant. A candy of 3.2 cm would be 4.6 px and is 7: one and a half times life. The child stands farther back and is drawn smaller, about 0.6 of that scale: the small hand is 5 px across, the head 13 with its bunch of hair beside it.

Where it departs from them. The balls in the tray are not left to chill first, and the new one is taken while it is soft. The kitchen, the hands and the child are made up.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'buckeye-candies'
FRAMES, SPEED = 48, 200
META = {"title": "Buckeyes", "category": "creative",
        "description": "A rainy night at a kitchen table in Ohio. Two hands dip a ball of peanut butter in melted chocolate, leave a pale round on top and set it in the last gap in the tray. Then a small hand comes up over the edge and feels about for it. One big finger gives the candy a push, the small hand sinks away with it, and there is a gap again. "
                       "#buckeyes #ohio #pixelart"}
# the series' text pairs: dark for pale mist, haze, noon and thaw skies; light for shaded rock, night, dusk, halls and workshops
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_kitchenwarm': pk.make_ramp(['#2A1A2C', '#5C3A40', '#966252', '#CE9668', '#F4CC92', '#FFF4D8']),
    'oh_rainpane': pk.make_ramp(['#0E1830', '#223652', '#425E7C', '#7690A4', '#B4C6CA', '#F2F6EC']),
    'oh_dipchoc': pk.make_ramp(['#1A0C14', '#3E1E1C', '#66382A', '#9A6446', '#D2A47E', '#FCEAD4']),
    'oh_peanut': pk.make_ramp(['#4C2A20', '#8A5630', '#C08A48', '#E4B872', '#F8DEA8', '#FFF8E2']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'oh_batter': pk.make_ramp(['#4A2414', '#90541E', '#CC8C32', '#F0BE64', '#FCE2A4', '#FFF8E0']),
    'oh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'oh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'oh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'oh_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ()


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: the row of the table's far edge; everything on the table hangs on it
PLAN = {False: 37, True: 29}
ROOM = ((0, 3.0), (20, 3.4), (37, 4.0))
PANE = ((0, .4), (12, .8), (25, 1.8), (31, 2.4))


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(k for k in table if k <= p)]


def limb(T, a, b, w, name, step):
    """A limb `w` wide from a to b with round ends."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    u = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    T.put(np.hypot(XX - ax - u * dx, YY - ay - u * dy) <= w / 2, name, step)


# ---- the window, the rain, the wall
BAR = 57
TRAILS = ((60, 3, 0), (62, 19, 2), (55, 11, 1), (59, 27, 3), (7, 8, 1), (9, 22, 0))    # (column, first row, wobble)
STILL = ((56, 5), (61, 11), (63, 7), (62, 16), (59, 21), (55, 17), (8, 4), (9, 13), (7, 17), (9, 19), (60, 2), (63, 24))
MORE = ((14, 3), (22, 6), (28, 11), (39, 9), (47, 5), (18, 12), (27, 15), (51, 12), (42, 14), (12, 9), (34, 17), (24, 10), (49, 17), (53, 3))


def window(T, art, p):
    E = PLAN[art]
    sill = E - 9
    T.put(box(0, 0, 63, E), 'oh_kitchenwarm', sky_steps(ROOM, YY))
    T.put(box(5, 0, 63, sill), 'oh_rainpane', sky_steps(PANE, YY + (0 if not art else 6)))
    if art:
        T.lift(box(5, 0, 63, sill), np.round(3 * np.clip(1 - np.hypot(XX - 33, (YY - 6) * 1.1) / 17, 0, 1)) * .5)
    for x, y in STILL + (MORE if art else ()):
        if y < sill - 1:
            T.lift(box(x, y, x, y), 1.8)
            T.lift(box(x, y + 1, x, y + 1), 3.4)
    for x, y0, w in TRAILS + (((16, 6, 1), (26, 17, 2), (43, 1, 0), (50, 12, 3)) if art else ()):
        y = (y0 + p) % BEATS
        for k in range(6):
            if 0 <= y - k < sill:
                T.lift(box(x, y - k, x, y - k), (4.6, 3.6, 1.4, 1.0, .6, .4)[k])
    T.put(box(BAR, 0, BAR + 1, sill), 'oh_kitchenwarm', 5.0)
    T.put(box(BAR, 0, BAR, sill), 'oh_kitchenwarm', 6.4)
    T.put(box(3, 0, 4, sill), 'oh_kitchenwarm', 5.6)
    T.put(box(0, sill, 63, sill), 'oh_kitchenwarm', 7.6)
    T.put(box(0, sill + 1, 63, sill + 1), 'oh_kitchenwarm', 5.2)
    T.put(box(0, sill + 2, 63, sill + 2), 'oh_kitchenwarm', 2.4)
    fold = (5.6, 4.6, 5.4, 4.2, 5.2, 4.0)                                # a curtain drawn to the side
    for x in range(6):
        T.put(box(x, 0, x, sill + 3 - (x == 5)), 'oh_cloth_teal', fold[x] - 1.2)
    if art:                                                             # the lamp over the table
        T.put(box(33, 0, 33, 2), 'oh_dipchoc', 1.4)
        T.sprite(['...ggg...', '..gGGgg..', '.gGGgggg.', 'gGGgggggg', '.wwwwwww.', '...www...'], 29, 8, dict(g=('oh_kitchenwarm', 6.4), G=('oh_kitchenwarm', 8.4), w=('oh_peanut', 9.6)))


# ---- the table and what stands on it
def table(T, art):
    E = PLAN[art]
    T.put(box(0, E, 63, 63), 'oh_shutter_green', 5.7)
    grain = vn(XX, YY * 8, 13, 5)
    T.put(box(0, E, 63, 63) & (grain > .7), 'oh_shutter_green', 6.1)
    T.put(box(0, E, 63, 63) & (grain < .22), 'oh_shutter_green', 5.3)
    T.put(box(0, E, 63, E), 'oh_shutter_green', 7.2)


GAP = (29, 8)                                                               # the last place in the tray, by the child
ROWS = ((11, 8), (20, 8), GAP, (14, 15), (23, 15), (32, 15), (11, 22), (20, 22), (29, 22), (14, 29), (23, 29), (32, 29))
TURN = (0, 1, 1, 2, 0, 1, 1, 2, 2, 0, 1, 2)
# the candies, 7 by 7: k chocolate, g its gloss, d its foot, P peanut, w one spot of light on it, q peanut in shade; the bare cap is a round with an even edge
BALL = (['..kkk..', '.kPPkk.', 'kPwPPkk', 'kPPPPkk', 'kkkkkkd', '.kgkkd.', '..ddd..'],
        ['..kkk..', '.kPPPk.', 'kPwPPPk', 'kPPPPPk', 'kkkkkkd', '.kgkkd.', '..ddd..'],
        ['..kkk..', '.kkPPk.', 'kkPwPPk', 'kkPPPPk', 'kkkkkkd', '.kgkkd.', '..ddd..'])
HALF = ['..PPP..', '.PwPPP.', 'PPPPPPP', 'PPPPPPP', 'kkkkkkd', '.kgkkd.', '..ddd..']
BARE = ['..PPP..', '.PwPPP.', 'PPPPPPP', 'PPPPPPP', 'PPPPPPq', '.PPPqq.', '..qqq..']
TONES = dict(k=('oh_dipchoc', 2.6), g=('oh_dipchoc', 6.4), d=('oh_dipchoc', 1.4), P=('oh_peanut', 7.4), w=('oh_peanut', 9.0), q=('oh_peanut', 4.2))


def ball(T, x, y, rows, shadow=False):
    """A candy round its middle (x, y)."""
    if shadow:
        T.lift(box(x - 1, y + 4, x + 3, y + 4) | box(x + 3, y + 3, x + 4, y + 3), -1.4)
    T.sprite(rows, x - 3, y + 3, TONES)


# the toothpick left in one candy: (which candy, its foot in the cap, its end), from the candy's middle; clear of the child and of every hand
STICK = {True: (11, (1, -2), (2, -9)), False: (8, (2, 0), (6, -3))}


# where the last candy is when it is not in the hand: pose: its middle from the table's far edge
FRESH = {9: GAP, 19: (29, 6), 20: (29, 4), 21: None}


def tray(T, art, p):
    E = PLAN[art]
    low = E + 34                                                            # its near rim: the last row of the art, below the face
    T.put(box(6, E + 3, 36, low), 'oh_denim', 6.6)
    T.put(box(6, E + 3, 36, E + 3) | box(6, E + 3, 6, low), 'oh_denim', 8.0)
    T.put(box(7, E + 4, 35, low - 1), 'oh_cloth_white', 5.4)
    T.put(box(7, E + 4, 35, E + 4), 'oh_cloth_white', 4.8)
    T.put(box(37, E + 6, 37, low), 'oh_shutter_green', 3.0)
    for i, (x, y) in enumerate(ROWS):
        if (x, y) == GAP or E + y > 62:
            continue
        ball(T, x, E + y, HALF if i == 5 else BALL[TURN[i]], True)
        which, foot, end = STICK[art]
        if i == which:
            limb(T, (x + foot[0], E + y + foot[1]), (x + end[0], E + y + end[1]), 1, 'oh_kitchenwarm', 4.6)
    at = at_pose(FRESH, p) if p >= 9 else None
    if at:
        ball(T, at[0], E + at[1], BALL[1], True)


BOWL = (46, 8)
GLINT = {0: 0, 1: 1, 2: 2, 3: 2, 4: 1}


NUT = (['.nnn.nn..', 'nNnnnnNn.', 'nnmnnnnnm', '.mmmnmmm.'], ['...nn.', '..nNnn', '..nnnm', '.nnnm.', 'nNnnm.', 'nnmnm.', '.mmm..'])


def peanuts(T, art):
    """A few nuts in their shells on the free end of the table."""
    E = PLAN[art]
    for x, y, i in ((41, 26, 0), (54, 31, 0), (47, 34, 1))[:3 if art else 1]:
        T.lift(box(x + 1, E + y + 1, x + len(NUT[i][0]) - 1, E + y + 1), -1.6)
        T.sprite(NUT[i], x, E + y, dict(n=('oh_batter', 5.0), N=('oh_batter', 6.8), m=('oh_batter', 3.4)))


def bowl(T, art, p):
    E = PLAN[art]
    x, y = BOWL[0], E + BOWL[1]
    r = lambda a, b, dy=0: ((XX - x) / a) ** 2 + ((YY - y - dy) / b) ** 2 <= 1
    T.put(box(x - 7, y + 9, x + 8, y + 12) | box(x - 4, y + 13, x + 6, y + 13), 'oh_shutter_green', 3.0)
    for k in range(7):
        T.put(r(9.8 - .07 * k * k, 5.6, k), 'oh_paint_blue', 4.6 - .24 * k)
    T.put(box(x - 4, y + 12, x + 3, y + 12), 'oh_paint_blue', 2.2)
    T.put(r(9.8, 5.6), 'oh_paint_blue', 7.6)
    T.put(r(8.6, 4.6), 'oh_dipchoc', 1.6)
    T.put(r(8.2, 4.0, .6), 'oh_dipchoc', 2.8)
    s = GLINT.get(p, 0)
    T.put(box(x - 6 + s, y - 2, x - 3 + s, y - 2) | box(x - 7 + s, y - 1, x - 6 + s, y - 1), 'oh_dipchoc', 6.4)


# ---- hands and arms of the grown-up
SKIN, S = 'oh_skin', 5.8
SLEEVE = 'oh_cloth_yellow'
BONES = (40.0, 38.0)                                                        # shoulder to elbow, elbow to wrist: the same in every pose
SHOULDER = {1: (68, 80), -1: (-10, 88)}
CUFF = 3.0                                                                  # from the wrist to the rolled cuff


def elbow(a, c, out):
    """The elbow between shoulder a and wrist c, on the side `out` (-1 left, 1 right)."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    u, f = BONES
    if not abs(u - f) < d <= u + f:
        raise ValueError(f'arm out of reach: {a} {c} {d:.1f}')
    m = (u * u - f * f + d * d) / (2 * d)
    k = np.sqrt(max(0, u * u - m * m))
    ends = [(a[0] + (m * dx + s * k * dy) / d, a[1] + (m * dy - s * k * dx) / d) for s in (1, -1)]
    return max(ends, key=lambda e: e[0] * out)


def arm(T, side, wrist, E, back):
    """The bare wrist from the back of the hand to the rolled cuff, a band across the arm, and the sleeve that runs out of the picture. Returns what to paint after the hand, so that its outline opens into the wrist."""
    a = (SHOULDER[side][0], SHOULDER[side][1] + E)
    e = elbow(a, wrist, side)
    ux, uy = (e[0] - wrist[0]) / BONES[1], (e[1] - wrist[1]) / BONES[1]
    along, across = (XX - wrist[0]) * ux + (YY - wrist[1]) * uy, np.abs((YY - wrist[1]) * ux - (XX - wrist[0]) * uy)
    cuff = (wrist[0] + ux * (CUFF + 2), wrist[1] + uy * (CUFF + 2))
    limb(T, back, cuff, 8.0, SKIN, S - 2.4)

    def rest():
        limb(T, back, cuff, 6.4, SKIN, S if side > 0 else S - .4)
        for w, step in ((5.5, 2.0), (4.7, 3.0)):
            T.put((along >= CUFF + 3) & (along <= BONES[1]) & (across <= w), SLEEVE, step)
        for w, step in ((6.2, 2.0), (5.2, 3.8)):
            T.put((along >= CUFF) & (along <= CUFF + 4.4) & (across <= w), SLEEVE, step)
    if side > 0:
        return rest
    rest()


# the hands: o edge, c the line between two fingers, r fingers farther back, s skin, l the fingers in front
HAND = {
    'pinch': ['.........ooooo...', '.....oooorrrrroo.', '....orrrrrrrrssso', '..ooocccccrrsssso', '.orrrrrrrrrrsssso', '.orrrrrccccssssso', '..oocccllllsssso.', '.ollllllllllssso.', 'ollllllllllssss..',
              '.oooooccccssss...', '.olllllllllsss...', '.ollllllllsss....', '..oooolllsss.....', '......oooss......'],
    'point': ['.....oooooo..........', '...oorrrrrroooo......', '..orrrrrcssssscoooo..', '.orrrrrcsssssccllllo.', '.orrrrcssssscllllllco', 'osssrcsssssclllllloo.', 'ossssssssssllllloo...', 'osssssssssslllco.....',
              'osssssssssscllllo....', 'ossssssssscllllllo...', '.ossssssscllllllo....', '..ossssscllllcoo.....', '...ossssoooooo.......', '....ossso............']}
WHERE = {'pinch': (-1, -9, 13, 7), 'point': (-19, -4, -15, 6)}                # the sprite's corner and the wrist, from the pinch or the finger tip
BACK = {'pinch': (10, 1), 'point': (-15, 6)}                                 # where the wrist begins in the back of the hand


def hand(T, side, how, x, y, E):
    """Arm and hand; (x, y) is the pinch or the finger tip."""
    a, b, u, v = WHERE[how]
    rest = arm(T, side, (x + u, y + v), E, (x + BACK[how][0], y + BACK[how][1]))
    T.sprite(HAND[how], x + a, y + b + len(HAND[how]) - 1, dict(o=(SKIN, S - 2.0), c=(SKIN, S - 1.6), r=(SKIN, S - .5), s=(SKIN, S), l=(SKIN, S + .6)))
    if rest:
        rest()


# the right hand's way: pose: (where the pinch is, what hangs on the stick)
RIGHT = {0: (51, 1, HALF), 1: (51, 3, 'in'), 2: (50, 3, 'in'), 3: (51, -2, BALL[1]), 4: (48, -1, BALL[1]), 5: (44, 0, BALL[1]), 6: (41, 0, BALL[1]), 7: (38, 1, BALL[1]), 8: (35, 1, BALL[1]), 9: (35, 2, None),
         10: (38, 1, None), 11: (42, 0, None), 12: (47, 0, None), 13: (51, 0, None), 22: (55, 1, None), 23: (57, 2, None), 24: (61, 3, None), 25: None, 28: (62, 3, BARE), 29: (58, 0, BARE), 30: (55, -2, BARE), 31: (51, -1, BARE)}
LEFT = {0: None, 16: (8, 23), 17: (18, 19), 18: (26, 14), 19: (27, 12), 20: (27, 10), 23: (25, 12), 24: (23, 13), 25: (17, 17), 26: (6, 23), 27: None}


def right(T, art, p):
    E, at = PLAN[art], at_pose(RIGHT, p)
    if at is None:
        return
    x, y, what = at
    y += E
    if what == 'in':
        T.sprite(['..PPP..', '.PwPPP.', '.PPPPP.'], x - 9, y + 5, TONES)
    elif what:
        ball(T, x - 6, y + 7, what)
        for k in range({3: 3, 4: 2}.get(p, 0)):                             # the last of the chocolate runs back into the bowl
            T.dot(x - 6, y + 11 + k, 'oh_dipchoc', 3.4)
    limb(T, (x, y), (x - 5, y + 5), 1, 'oh_wool', 8.6)
    hand(T, 1, 'pinch', x, y, E)


def left(T, art, p):
    at = at_pose(LEFT, p)
    if at:
        hand(T, -1, 'point', at[0], at[1] + PLAN[art], PLAN[art])


# ---- the child behind the table: hair, brow and eyes over the edge, one hand that comes across it
KID, K = 'oh_skin', 6.8
HAIR = 'oh_batter'
# h hair, H light on it, d its shade, t the tie, s skin, e eyes, n nose, c cheeks, m mouth
HEAD = ['......hhhhhhh...', '....hhHHHhhhhh..', '...hhHhhhhhhhhh.', '..thhhhhhhhhssh.', 'hhthhhhhssssssh.', 'Hhhdssessssessh.',
        '.hhdssessssesss.', '...dsccsnssccss.', '....ssssssssss..', '....ssssmmssss..', '.....ssssssss...', '.....ssssssss...']
HAPPY = ['Hhhdssessssessh.', '.hhdsesessesess.']
SMILE = ['....sssmssmsss..', '....ssssmmssss..']
RISE = {0: 0, 12: 2, 13: 5, 14: 9, 26: 5, 27: 3, 28: 0}      # its rows over the edge; two more in the art when it is all the way up
HX = 19
SMALL = {'open': ['.sss..', 'sssstt', 'sssst.', 'sfsfs.'], 'shut': ['.sss.', 'sssss', 'sfsfs', 's.s.s'], 'up': ['s.......t', 'ss.....tt', '.ss...ts.', '..sssss..']}
# the small hand: pose: (shape, its middle column, its lowest row from the table's edge)
REACH = {14: ('open', 30, 2), 15: ('open', 30, 4), 16: ('open', 32, 4), 17: ('open', 28, 4), 18: ('open', 30, 4), 21: ('shut', 29, 4), 22: 'up', 24: 'down', 25: None}


def child(T, art, p):
    r = at_pose(RISE, p)
    if r:
        r += 2 * (art and r == 9)
        happy, rows = p in (22, 23, 24), list(HEAD)
        if happy:
            rows[5:7] = HAPPY
            if art:                                                         # the smile; on the face the table hides it
                rows[8:10] = SMILE
        cheek = ('oh_tulippink', 7.0) if happy else (KID, K - .6)
        T.sprite(rows[:r + 1], HX - 9, PLAN[art], dict(h=(HAIR, 3.6), H=(HAIR, 5.0), d=(HAIR, 2.6), t=('oh_tulippink', 5.4), s=(KID, K), e=('oh_hair', .8), n=(KID, K - 1.4), c=cheek, m=(KID, K - 2.8)))


def small_hand(T, art, p):
    """The small hand across the edge: a striped sleeve, its cuff, the hand; later the hand held up behind the table with the candy in it."""
    E = PLAN[art]
    k = dict(s=(KID, K), t=(KID, K + .8), f=(KID, K - 1.8))
    if 13 <= p <= 26:
        T.sprite(['sfsfs', 'sfsfs'], 10, E + 1, k)                            # the other hand holds on to the edge
    at = at_pose(REACH, p) if p >= 14 else None
    if not at:
        return
    if at in ('up', 'down'):
        was = T.copy()
        d = 0 if at == 'up' else 4
        T.put(box(30, E - 1 + d, 34, E - 1 + d), 'oh_tulippink', 5.4)
        T.put(box(30, E - 2 + d, 34, E - 2 + d), 'oh_tulippink', 7.4)
        ball(T, 32, E - 6 + d, BALL[1])
        T.sprite(SMALL['up'], 28, E - 3 + d, k)
        T.step[E:], T.name[E:] = was.step[E:], was.name[E:]
        return
    how, x, low = at
    low += E
    rows = SMALL[how]
    top = low - len(rows) + 1
    for y in range(E, top):
        T.put(box(x - 2, y, x + 1, y), 'oh_tulippink', 5.4 if (y - low) % 2 else 7.4)
    if how == 'shut':
        ball(T, x, low, BALL[1])
    T.sprite(rows, x - 3 if how == 'open' else x - 2, low, k)


def scene(p, art):
    p %= BEATS
    T = Tones()
    window(T, art, p)
    child(T, art, p)
    table(T, art)
    tray(T, art, p)
    peanuts(T, art)
    bowl(T, art, p)
    small_hand(T, art, p)
    left(T, art, p)
    right(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'buckeye candies')


if __name__ == '__main__':
    panes = {'rainy pane': [(y, pk.shade('oh_rainpane', s)) for y, s in PANE if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=panes)
    pk.finish(problems, code)
