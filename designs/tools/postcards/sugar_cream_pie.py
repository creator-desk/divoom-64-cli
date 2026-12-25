"""sugar-cream-pie: a pale pie made of the last things in the cupboard, one nudge of the pan, and a whole family that trembles along with the filling; one of the Indiana series, held for 19 May 2029, on a 64x64 LED panel.

The picture. A kitchen in the evening, a bowl of milk glass lit under the ceiling, dusk over a dark hedge in the window. On the wall the cupboard stands open and is almost empty: one bare shelf, and below it a bag of flour, a blue bag of sugar and the cream jug. The oven still glows behind the cook. On the table stands a big custard-yellow cream pie with a crimped rim in a light tin, a cloud of nutmeg over its middle, with the folded oven cloth and a stack of plates beside it. Round it from left to right: the smallest in a yellow shirt on a chair at the table's end, a girl in blue, the grandmother with silver curls and a coral blouse, and the cook, a man of forty with a light green shirt and a white apron.

The story (48 frames at 200 ms on a three-frame beat, 32 poses). The smallest leans in and gives the tin one nudge with a finger. The filling heaps up on one side, sinks on the other, and swings back. The child sways with it, a beat later the girl, whose hair comes after her head, then the grandmother, whose top curls do the same, then the cook, and at last the jug on its shelf. Heads go two pixels to either side, shoulders one, hips stay. Four starts that differ within half a sway keep any two people from turning round on the same frame. The grandmother's hand comes out over the cloth, waits a moment, and lays one finger on the rim. The filling stands still, and then one after another so does everybody, in the order in which it began. Quiet. All look at the pie.

How the loop closes. The grandmother takes her finger away. The smallest looks round at the others and turns back, the finger goes out again and stops a hand's breadth from the tin: the next pose is the first nudge.

What the plan's line names and how it is told. That the cook opened the cupboard and baked the pie is told by what is left of it: the open door, the three things on the shelf, the oven's glow, the cloth under his hand. The nudge and the trembling are the movement.

The face. The light text pair stands on the dark part of the kitchen wall, which is a plain gradient; the lamp hangs at the left of the text, the cupboard at its right. Heads begin at row 28; above it only the jug moves, at columns 56 to 62. The art version is the same table seven rows higher, with the lamp over it, its light on the wall, more window and the hanging cloth.

Facts, from pages that were read. Indiana Historical Society: sugar is the one ingredient common to all versions, most have cream or milk and nutmeg, cinnamon or vanilla, some have flour or cornstarch; it is made without fruit of the season, therefore a desperation pie; it probably began in Shaker communities and later came up by itself in Amish baking. Visit Indiana, recipe page: it was called desperation pie because what goes into it was found in almost any pantry; nutmeg goes on top before baking; the pie sets as it cools. Visit Indiana, state emblems page: the unofficial state pie, also called Hoosier pie; a resolution to make it the official one passed the State Senate in 2009. Seen in search results only, pages not opened: public radio and several recipe pages bake it in a pie plate of 9 inches (0.23 m). Refused to open, so unread: Atlas Obscura and Saveur.

Sizes. The cook is 20 rows from crown to table edge, which is about a metre in life: 20 px to the metre. The pie is 25 px wide, 1.25 m at that scale, about five times life size, because the picture is about it; at its true 5 px nobody would see it tremble. The heads are about twice life size, as in the rest of the series. The cupboard is 16 px, 0.8 m.

Set here: `sway`, one table of eight poses that everything takes over with its own delay, so that cause and order can be read in `STARTS`; `pie`, a filling that leans inside a rim that stands still; `ring`, the edge of an oval numbered along its way, for a crimped crust.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sugar-cream-pie'
FRAMES, SPEED = 48, 200
META = {"title": "The Wobble", "category": "creative",
        "description": "An Indiana kitchen in the evening. The cupboard is almost empty: sugar, flour and a jug of cream, and out of just that comes a big pale pie dusted with nutmeg. The smallest one gives the pan one nudge with a finger. The filling trembles, and then everybody at the table trembles along with it, one after another, right up to the cream jug on its shelf, until grandmother lays a finger on the rim. Quiet. Nobody would ever do that again. "
                       "#indiana #pie #family #kitchen #pixelart"}
# the series' light text pair, for deep walls
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_petrol': pk.make_ramp(['#0C2230', '#12465A', '#1E7086', '#4EA0AE', '#A0D0D2', '#E8F6F0']),
    'in_homekitchen': pk.make_ramp(['#3A1E20', '#70403A', '#AE7056', '#DCA278', '#F6D2A2', '#FFF6DC']),
    'in_custard': pk.make_ramp(['#8E5E34', '#C89A54', '#ECCB86', '#F8E3A8', '#FEF2CA', '#FFFCEC']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'in_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'in_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'in_loafcrust': pk.make_ramp(['#562E1A', '#965A2A', '#CC9048', '#EABE7C', '#FAE2B8', '#FFFCF0']),
    'in_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'in_lampwindow': pk.make_ramp(['#5A2A1E', '#A85A1E', '#EC9C2E', '#FFC858', '#FFE89E', '#FFFBE6']),
    'in_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'in_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'in_wetevening': pk.make_ramp(['#10162E', '#232E50', '#42527A', '#7A7C9A', '#C8A894', '#FFE2AC']),
    'in_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'in_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'in_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'in_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'in_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
})
# drawn in quarter steps
FINE = ('in_homekitchen', 'in_wetevening',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def oval(x, y, rx, ry):
    return ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 <= 1


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan, in the rows of the face version; the art version stands UP rows higher and shows the lamp above and more of the table below
UP = {False: 0, True: 7}
BACK, EDGE = 48, 62                                                          # the first row of the table's top, and its front edge
WALL = 'in_homekitchen'
STOPS = {False: ((0, .3), (12, .9), (25, 1.7), (40, 2.4)), True: ((0, .4), (14, 1.2), (30, 1.9))}
CLOTH = 'in_petrol'


# ---- the wobble: one sway of eight poses (2.4 s), handed on from the filling to the last thing in the room; the starts of the four people
#        are chosen so that no two of them turn round on the same frame
SWAY = (2, 2, 2, 0, -2, -2, -2, 0)
STARTS = {'pie': 1, 'tot': 2, 'girl': 4, 'gran': 7, 'cook': 9, 'jug': 11}
LASTS = 11


def sway(who, p):
    """How far a head leans at pose p: two pixels to the right, to the left, or not at all. Shoulders, filling and jug go half as far."""
    q = p - STARTS[who]
    return SWAY[q % 8] if 0 <= q < LASTS else 0


# ---- the room
def lamp(T, x, y):
    """A bowl of milk glass on a cord."""
    T.put(box(x, 0, x, y - 1), 'in_darkwood', 1.0)
    for j, (a, s) in enumerate(((1, None), (3, 6.4), (4, 7.6), (5, 8.6), (5, 9.4), (3, 9.8))):
        T.put(box(x - a, y + j, x + a, y + j), *(('in_darkwood', 3.0) if s is None else ('in_lampwindow', s)))
        if s:
            T.put(box(x + a - 1, y + j, x + a, y + j), 'in_lampwindow', s - 1.4)


def cupboard(T, x, y, tilt):
    """The cupboard on the wall with its door open to the left: an empty shelf, and below it a bag of flour, a blue bag of sugar and the cream jug."""
    T.put(box(x, y, x + 15, y + 17), 'in_paint_cream', 5.6)
    T.put(box(x, y, x + 15, y), 'in_paint_cream', 7.0)
    T.put(box(x + 1, y + 2, x + 14, y + 15), WALL, 2.6)
    for j in (2, 8):
        T.put(box(x + 1, y + j, x + 14, y + j), WALL, 1.2)
    T.put(box(x + 1, y + 7, x + 14, y + 7), 'in_paint_cream', 5.0)
    for i in range(2):                                                       # the door, seen almost from its edge
        T.put(box(x - 2 + i, y - 1 + i, x - 2 + i, y + 18 - i), 'in_paint_cream', 7.0 - i)
    L = {'w': ('in_jutesack', 8.2), 'W': ('in_jutesack', 6.8), 'v': ('in_jutesack', 5.0), 'b': ('in_shirtblue', 4.4), 'B': ('in_shirtblue', 3.0), 'n': ('in_shirtblue', 6.2), 'c': ('in_cloth_white', 9.6), 'C': ('in_cloth_white', 7.4), 'k': ('in_cloth_white', 3.6)}
    T.sprite(['.vv.', 'wwWv', 'vvvv', 'wwWv', 'wwWv', 'wwWv'], x + 1, y + 15, L)
    T.sprite(['nnB', 'BBB', 'bbB', 'bbB'], x + 5, y + 15, L)
    for j, r in enumerate(('cccC.', '.cCkk', '.cC.k', 'cccCk', 'cccC.', 'cccC.')):    # the jug's foot stays where it stands
        T.sprite([r], x + 9 + tilt * (j < 5), y + 10 + j, L)


def room(T, art, p):
    u = UP[art]
    T.put(YY >= 0, WALL, whole(np.interp(YY, *zip(*STOPS[art])), 4))
    if art:                                                                  # the lamp's light on the wall
        T.step[:] += whole(.8 * np.clip(1 - np.hypot(XX - 21, (YY - 9) * 1.3) / 24, 0, 1), 4)
    # the window behind the children and the grandmother: the evening outside
    x0, x1, y0 = 1, 42, 15 if art else 27
    T.put(box(x0 - 1, y0 - 1, x1 + 1, BACK), 'in_paint_cream', 5.4)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y0 - 1), 'in_paint_cream', 6.6)
    v = (YY - y0) / (BACK - 1 - u - y0)
    glass = box(x0, y0, x1, BACK)
    T.put(glass, 'in_wetevening', whole(3.8 + 4.0 * np.clip(v / .62, 0, 1) ** 1.3, 4))
    T.put(glass & (YY >= BACK - 8 - u + np.round(1.2 * np.sin(XX / 4.0) + .6 * np.sin(XX / 1.7))), 'in_cedar', 2.2)
    T.put(box(0, BACK - 2 - u, 16, 63), WALL, 1.8)                            # under the sill
    T.put(box(0, BACK - 2 - u, x1 + 1, BACK - 2 - u), 'in_paint_cream', 5.0)
    for x in (14, 28):
        T.put(box(x, y0, x, BACK - 3 - u), 'in_paint_cream', 5.0)
    # pale tiles behind the cook, and the range with its warm oven
    T.put(box(x1 + 2, 27 - u + (u and 1), 63, BACK - u), 'in_plastercream', 5.9)
    T.put(box(x1 + 2, 27 - u, 63, 63) & ((YY + u - 27) % 5 == 4), 'in_plastercream', 5.0)
    T.put(box(x1 + 2, 39 - u, 63, BACK - u), 'in_seaglaze', 5.4)
    T.put(box(x1 + 2, 38 - u, 63, 38 - u), 'in_steel', 2.4)
    T.put(box(57, 41 - u, 63, 47 - u), 'in_steel', 2.4)
    T.put(box(57, 42 - u, 63, 46 - u), 'in_lampwindow', 4.6)
    T.put(box(57, 45 - u, 63, 46 - u), 'in_lampwindow', 6.0)
    T.put(box(57, 40 - u, 63, 40 - u), 'in_steel', 8.0)
    T.sprite(['.kkkkk', 'pPPPPP', 'pPPPPP', '.PPPPP'], 58, 37 - u, {'k': ('in_steel', 7.6), 'p': ('in_steel', 6.6), 'P': ('in_steel', 4.6)})
    lamp(T, 21 if art else 6, 4 if art else 9)
    cupboard(T, 48, 0 if art else 6, sway('jug', p) // 2)


def table(T, u):
    on = (YY >= BACK - u) & (XX >= 14 - (YY + u - BACK) * .25)
    T.put(on, CLOTH, 3.4)
    T.put(on & (YY == BACK - u), CLOTH, 4.6)
    T.put(on & (YY >= EDGE - u), CLOTH, 2.6)
    T.put(on & (YY == EDGE - u), CLOTH, 5.0)
    T.put(on & (YY > EDGE - u) & ((XX - 12) % 7 == 3), CLOTH, 2.0)


# ---- the pie
PIE = (29, 53.5)
#        the nutmeg, a loose cloud in the middle: across, down, step of the custard ramp
DUST = ((-7, 0, 5), (-5, 1, 5), (-5, -1, 5), (-4, -1, 4.4), (-3, 1, 4.4), (-2, 0, 2.6), (-2, 1, 5), (-1, 0, 4.4), (0, -1, 5), (1, 1, 2.6), (1, 0, 4.4), (2, 0, 5), (2, -1, 4.4), (4, -1, 2.6), (4, 1, 4.4), (5, 0, 5), (6, 0, 4.4))


def ring(x, y, rx, ry):
    """The outermost pixels of an oval, and their number from the left round the back: every third is the crease of a crimped rim."""
    on = oval(x, y, rx, ry)
    inner = on.copy()
    inner[1:-1, 1:-1] = on[1:-1, 1:-1] & on[:-2, 1:-1] & on[2:, 1:-1] & on[1:-1, :-2] & on[1:-1, 2:]
    edge = on & ~inner
    rows, cols = np.nonzero(edge)
    n = np.zeros((N, N))
    order = np.argsort(np.arctan2((rows - y) * rx / ry, cols - x))
    n[rows[order], cols[order]] = np.arange(len(order))
    return edge, n


def pie(T, u, k):
    """The pie in its tin, a little from above. The crimped rim stands still; k (-1, 0, 1) is where the filling leans: it heaps up on that side and sinks on the other."""
    x, y = PIE[0], PIE[1] - u
    T.put(oval(x + 1, y + 6, 11.5, 2.4), CLOTH, 1.4)
    for j in range(7):                                                       # the tin: sides that slope in to its foot
        w = 11.6 - .5 * j
        T.put(box(x - w, y + .5 + j, x + w, y + .5 + j), 'in_steel', whole((8.6 if j < 6 else 7.0) - .13 * (XX - x + 4), 2))
    T.put(oval(x, y, 12.5, 5.2), 'in_loafcrust', 5.0)
    edge, n = ring(x, y, 12.5, 5.2)
    T.put(edge, 'in_loafcrust', np.where(n % 3 == 2, 3.0, 7.0))
    T.put(oval(x, y + .1, 10.6, 3.7), 'in_loafcrust', whole(3.4 + 1.6 * (YY > y), 2))
    lift = k * (XX - x) / 10
    top = ((XX - x - .6 * k) / 10.2) ** 2 + ((YY - (y + .4 - 1.1 * lift)) / 3.3) ** 2
    fill = (top <= 1) & (oval(x, y + .1, 10.6, 3.7) | (lift > .3) & oval(x, y - .4, 11.4, 4.2))
    T.put(fill, 'in_custard', whole(6.4 + .6 * lift - 1.0 * (top > .8) * (YY > y), 2))
    for a, b, tone in DUST:
        T.dot(x + a + k, np.floor(y + .5 + b - .8 * k * a / 10 + .5), 'in_custard', tone)
    a, b = x + 5 * k - 4 * (k == 0), y - 1.5 - abs(k)
    T.put(oval(a, b, 4.2, 1.2) & fill, 'in_custard', 7.0)
    T.put(oval(a, b, 2.6, .8) & fill, 'in_custard', 8.6)


# ---- the people
def person(skin, tone, hair, light, cloth, step):
    """The letters of one person: s skin, n its light on the nose, l the back of a hand under the lamp, m the mouth, k the ear, h hair, H its light, g its shade, e eye, q cloth, a its light, d its shade."""
    return dict(s=(skin, tone), n=(skin, tone + .7), l=(skin, tone + 1.5), m=(skin, tone - 1.0), k=(skin, tone - .6), h=('in_hair', hair), H=('in_hair', light), g=('in_hair', hair - 1.4 if hair > 2 else hair), e=('in_hair', 0),
                q=(cloth, step), a=(cloth, step + .9), d=(cloth, step - 1.5))


WHO = {'cook': person('in_skincoffee', 4.8, .6, 2.2, 'in_paint_green', 6.4),
       'gran': person('in_skincoffee', 5.0, 8.4, 9.6, 'in_coral', 5.0),
       'girl': person('in_skinchestnut', 5.0, .8, 2.6, 'in_shirtblue', 3.8),
       'tot': person('in_skinchestnut', 5.2, 1.4, 3.0, 'in_cloth_yellow', 6.0)}
HEAD = {'cook': ['..hhhhhh..', '.hhhHhhhh.', '.hhhhhhhh.', '.hssssssh.', '.ssssssss.', 'kssssssssk', '.ssssssss.', '.ssssssss.', '.ssssssss.', '..ssssss..'],
        'gran': ['..hHh.hh..', '.hhhHhhHh.', 'hHhghhhghh', 'hhhhhghhhH', 'ghssssssHg', 'hhsssssshh', '.gssssssg.', '.ssssssss.', '.ssssssss.', '..ssssss..'],
        'girl': ['...hhhh...', '..hhHhhh..', '.hhhhhhHh.', '.hhsssshh.', 'hhsssssshh', 'Hhsssssshh', 'hhsssssshH', 'hHsssssshh', 'hhsssssshh', '..ssssss..'],
        'tot': ['..hHhhh...', '.hhhhhhHh.', 'hhhHhhhhhh', 'hhhhhhhhHh', 'hhsssssshh', 'hssssssssh', '.ssssssss.', '.ssssssss.', '..ssssss..']}
SIDE = ['..hHhhh..', '.hhhhhHh.', 'hhHhhhhh.', 'hhhhhsss.', 'hHhhssss.', 'hhksssss.', '.hssssssn', '..ssssss.', '..ssssss.']
#        the first column of the head and the row of the chin; the middle of the chest, its top row, half its width
AT = {'cook': (46, 37), 'gran': (30, 38), 'girl': (16, 40), 'tot': (2, 41)}
CHEST = {'cook': (51, 38, 6.5), 'gran': (35, 39, 5.5), 'girl': (21, 41, 5.0), 'tot': (6, 42, 4.5)}


def head(T, who, u, dx, look, eyes, lag):
    """look: -1, 0, 1, turned a column to the left or right; 'side' for the child's profile. eyes: 'open', 'low' (a row lower), 'shut'. lag: where the grandmother's top curls and the ends of the girl's hair still are."""
    C, (x, foot) = WHO[who], AT[who]
    x, foot = x + dx, foot - u
    if look == 'side':
        T.sprite(SIDE, x, foot, C)
        T.dot(x + 6, foot - 3 + (eyes == 'low'), *C['m' if eyes == 'shut' else 'e'])
        T.dot(x + 6, foot - 1, *C['m'])
        T.dot(x + 5, foot - 1, *C['m'])
        return
    rows = HEAD[who]
    if who == 'girl':
        for j, r in enumerate(('hhhhhhhhhh', 'hhhhhhhhhH', 'hHhhhhhhhh', '.hhhhhhhh.')):    # the further down, the later
            T.sprite([r], (x if j == 0 else AT[who][0] + lag if j > 1 else (x + AT[who][0] + lag) // 2), foot - 3 + j, C)
    for j, r in enumerate(rows):
        r = r.replace('h', '.').replace('H', '.') if who == 'girl' and j > 6 else r
        T.sprite([r], (AT[who][0] + lag if who == 'gran' and j == 0 else x), foot - len(rows) + 1 + j, C)
    v = foot - 4 + (eyes == 'low')
    for i in (3, 6):
        T.dot(x + i + look, v, *C['m' if eyes == 'shut' else 'e'])
    T.dot(x + 4 + (look > 0), foot - 2 - (eyes != 'low'), *C['n'])
    for i in (4, 5):
        T.dot(x + i + look, foot - 1, *C['m'])


def chest(T, who, u, dx):
    """From the shoulders to below the table's edge: the upper five rows lean, the rest stays."""
    C, (x, y, w) = WHO[who], CHEST[who]
    for j in range(18):
        q = x + (dx if j < 5 else 0) + .5
        a = w - (2 if j == 0 else 1 if j == 1 else 0)
        row = (YY == y + j - u) & (np.abs(XX - q + .5) <= a)
        T.put(row, *C['q'])
        T.put(row & (np.abs(XX - q + .5) > w - 1), *C['d'])
        if j == 0:
            T.put(row & (np.abs(XX - q + .5) < 2), *C['k'])
        if who == 'cook' and j:
            T.put(row & (np.abs(XX - q + .5) <= 3.5) & ((j > 2) | (np.abs(XX - q + .5) > 2.4)), 'in_cloth_white', 8.2 if j < 9 else 7.0)


BONE = {'cook': 5.2, 'gran': 4.8, 'girl': 4.6, 'tot': 4.6}
SHOULDER = {('cook', 'l'): (46.0, 40.5), ('cook', 'r'): (57.0, 40.5), ('gran', 'l'): (31.0, 41.0), ('gran', 'r'): (40.0, 41.0), ('girl', 'l'): (17.0, 43.0), ('girl', 'r'): (25.0, 43.0), ('tot', 'l'): (9.5, 44.5), ('tot', 'r'): (9.0, 44.5)}
ARMS = []


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


HAND = {'flat': ['.ss', 'sss'], 'flatr': ['ss.', 'sss'], 'point': ['ss..', 'ssss', 's...'], 'over': ['lll', 'nnn', 's..'], 'touch': ['lll', 'nnn', 's..', 's..'], 'rest': ['sss', 'sss']}


def arm(T, who, w, wrist, u, hand='flat', dx=0, side=None):
    """One arm; w is l or r as we see it; wrist in the rows of the face. A short sleeve and a bare forearm; the grandmother's sleeves are long, with a light cuff."""
    C, bone = WHO[who], BONE[who]
    a = SHOULDER[who, w]
    a = a[0] + dx, a[1]
    e = joint(a, wrist, side or (1 if w == 'l' else -1), bone)
    ARMS.append((who, w, a, e, wrist))
    a, e, c = ((q[0], q[1] - u) for q in (a, e, wrist))
    upper, fore = along(a, e, 1.15), along(e, c, .95)
    on = upper | fore
    rim = np.zeros_like(on)
    rim[:, 1:] |= on[:, :-1]
    rim[:, :-1] |= on[:, 1:]
    T.put(rim & ~on & (T.name == T.index(C['q'][0])), *C['d'])
    T.put(fore, *C['a' if who == 'gran' else 's'])
    T.put(upper, *C['a'])
    if who == 'gran':
        T.put(fore & (np.hypot(XX - c[0], YY - c[1]) < 2.7), C['q'][0], 7.6)
    rows = HAND[hand]
    T.sprite(rows, int(np.floor(c[0] + .5)) - 1, int(np.floor(c[1] + .5)) - 1 + len(rows), C)


# ---- what happens, pose by pose
#        the smallest: wrist and hand of the arm that nudges
NUDGE = {0: ((14.6, 52.2), 'point'), 2: ((12.6, 51.6), 'point'), 4: ((12.4, 51.4), 'flat'), 28: ((12.6, 51.0), 'point'), 30: ((13.4, 51.6), 'point')}
TOT = {0: ('side', 'open'), 26: (0, 'low'), 27: (1, 'low'), 29: ('side', 'open')}
#        the grandmother: the arm that ends it
CALM = {0: ((41.6, 48.6), 'flat'), 10: ((41.6, 48.0), 'over'), 12: ((37.6, 49.0), 'touch'), 24: ((41.6, 48.0), 'over'), 25: ((41.6, 48.6), 'flat')}
LOOK = {'girl': 0, 'gran': -1, 'cook': -1}
EYES = {'girl': {0: 'open', 4: 'low', 29: 'open'}, 'gran': {0: 'open', 7: 'low', 28: 'open'}, 'cook': {0: 'open', 9: 'low', 30: 'open'}}


def scene(p, art):
    p %= BEATS
    u = UP[art]
    T = Tones()
    room(T, art, p)
    d = {w: sway(w, p) for w in STARTS}
    d['tot'] += 2 * (p < 2)                                                        # leaning into the nudge
    for who in ('girl', 'gran', 'cook'):
        chest(T, who, u, d[who] // 2)
        head(T, who, u, d[who], LOOK[who], at_pose(EYES[who], p), sway(who, p - 1))
    table(T, u)
    arm(T, 'gran', 'l', (33.0, 47.6), u, 'rest', d['gran'] // 2)
    pie(T, u, d['pie'] // 2)
    # a stack of plates that waits
    T.sprite(['..llllllll..', 'lppppppppppl', 'PllllllllllP', '.dddddddddd.', 'PllllllllllP', '.dddddddddd.', 'PllllllllllP', '..dddddddd..'], 51, 61 - u, {'l': ('in_shirtblue', 6.8), 'p': ('in_shirtblue', 5.6), 'P': ('in_shirtblue', 5.0), 'd': ('in_shirtblue', 2.6)})
    # the oven cloth under his hand
    T.sprite(['ppppppp.', 'ppppppp.', '.ppppppp', '.ppppppp', '.PPPPPPP'], 45, 53 - u, {'p': ('in_cloth_plum', 5.4), 'P': ('in_cloth_plum', 3.6)})
    arm(T, 'cook', 'l', (48.0, 49.3), u, 'flatr', d['cook'] // 2)
    arm(T, 'cook', 'r', (56.5, 49.3), u, 'flat', d['cook'] // 2)
    arm(T, 'girl', 'l', (19.4, 48.6), u, 'flatr', d['girl'] // 2)
    arm(T, 'girl', 'r', (23.6, 48.4), u, 'flat', d['girl'] // 2)
    w, h = at_pose(CALM, p)
    arm(T, 'gran', 'r', w, u, h, d['gran'] // 2, side=-1 if h == 'touch' else 1)
    if h == 'touch':                                                         # the finger on a light scallop, and its shadow
        T.put(box(35, 50 - u, 36, 51 - u) | box(38, 51 - u, 39, 52 - u), 'in_loafcrust', 7.0)
        T.dot(38, 51 - u, 'in_loafcrust', 1.0)
    # the smallest, on a chair at the table's end
    T.put(box(0, 43 - u, 1, 63), 'in_darkwood', 4.4)
    T.put(box(2, 57 - u, 10, 63), WALL, 1.4)                                  # the floor in the shade under the chair
    arm(T, 'tot', 'l', (12.6, 48.0), u, 'flat', d['tot'] // 2, side=1)
    chest(T, 'tot', u, d['tot'] // 2)
    T.put(box(1, 55 - u, 10, 58 - u), 'in_denim', 3.2)
    T.put(box(1, 58 - u, 10, 58 - u), 'in_denim', 2.0)
    T.put(box(0, 59 - u, 10, 60 - u), 'in_darkwood', 4.4)
    T.put(box(9, 61 - u, 9, 63), 'in_darkwood', 3.0)
    look, eyes = at_pose(TOT, p)
    head(T, 'tot', u, d['tot'], look, eyes, 0)
    w, h = at_pose(NUDGE, p)
    arm(T, 'tot', 'r', w, u, h, d['tot'] // 2, side=1)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the wobble')


if __name__ == '__main__':
    skies = {'the kitchen wall': [(y, pk.shade(WALL, s)) for y, s in STOPS[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
