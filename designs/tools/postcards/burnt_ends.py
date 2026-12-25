"""burnt-ends: a cook chops the dark ends of a brisket at a lit counter, the whole queue nods at each chop and moves up one step at each tray, and whoever has eaten goes round the back and stands in line again; Burnt Ends, for the Missouri series, held for 16 April 2029, on a 64x64 LED panel.

The picture. Dusk in Kansas City, blue going to mauve, and a long brick-red canopy with small blue lamps under it. At the left the lit window of a stand: a cook of about 45, dark brown, a plain blue cloth tied at the nape, a black apron over a grey-green shirt with the sleeves rolled up, behind a broad pale block. On the block lie a low dark loaf of brisket, one end cut open and red-brown inside, with a soft wisp of steam over it, a few glazed cubes and a chopper. A steel counter runs on to the right, and at its end stands the queue on the pavement, one behind another: a stout older man in a mustard coat, a tall young woman in a plum jumper with her hair up, a child in green, and somebody with a black bob and a light blue top.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Four rounds of eight poses, one round for each of the four. The chopper goes up a little way and comes straight down at the cut end, and at that moment every head in the queue nods. The cook lays the chopper flat, a small heap of cubes goes into a paper tray, she slides it along the counter, the first in the queue has a hand on it before she lets go, and then all feet step at once, in the same poses and by the same width. When the child is first, a tray would be no use, for the child's chin is no higher than the steel: the cook leans over, reaches across and holds one cube down, and the child reaches up for it.

How the loop closes. Nobody ever leaves. Who has been served passes behind the post, is gone in the next pose, and comes back at the right with the last cube at the mouth, just in time to be the end of the queue. After four rounds everybody has been served once and stands exactly where the first pose had them. So the queue is never any shorter, and that is the joke. Nor is the brisket, which no brisket manages.

The chopper. The hand sits on the back of a broad blade, as on a scraper: it has an edge below and no point, so there is no way in which it could be aimed at anybody. It rises four rows, never above her chest, and comes down only on the meat. The other hand gives, this one never does.

The face. Clock and date stand in the light text pair on the dusk above the canopy, which is plain at columns 10-54 above row 26. Four whole people fit beside a cook because each has nine columns, seven of them body, and because the one who is served leaves behind the post and not past the others. The art version stands ten rows higher and shows the town behind the canopy with a few lit windows, and the pavement and its kerb.

Facts, each from a page that was read. Feast Magazine (St. Louis): burnt ends are cubed chunks from the point half of a slow-smoked brisket, which is the fatter half; in Kansas City they were at first trimmings that went to whoever asked, and later became the dish itself. Tasting Table: the point is smoked for up to 16 hours and chopped into bite-sized pieces, and samples stood on the counter for those who waited in line. Kansas City PBS made a series on them and calls them the city's most iconic dish. No journal or organisation that was read gives the cubes a size; the recipe pages agree on about an inch, 2.5 cm. U.S. Access Board, ADA Standards 904.4: a sales or service counter has a part no higher than 36 inches, 91 cm. Compton Verney, British Folk Art Collection: an old chopping block, perhaps a butcher's, is 62 cm high; dealers' records of American maple blocks on legs give 84 to 87 cm.

Sizes. The queue gives one scale, 11.5 px to the metre: the young woman is 22 px with her hair up, about 19 without it, the older man 18, the one in blue 17, the child 14, 1.2 m. The cook is drawn on the same scale: the head is 8 px wide and 8 high with the cloth, the older man's 7 by 7, and the arms are 8 px against 6.6. We look down a little on the counter, so its top is eight rows deep, from 0.6 m at the front edge to 1.2 m at the back, 0.9 m in the middle, and the cook behind it stands higher in the picture. The block is 5 px thick on the counter's inner end, not a block on legs. A cube is 3 px wide and high on the block, some ten times life, and 2 px in a hand or a tray: at true size it would be a third of a pixel. The loaf is 9 px long, 0.8 m, about three times the point of a brisket.

Where it departs from them. The cubes go back into the smoker with sauce for an hour or more before they shine; here they come off the knife already glazed. The people, the stand and the second helping are made up, and no real place is meant.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'burnt-ends'
FRAMES, SPEED = 48, 200
META = {"title": "Burnt Ends", "category": "creative",
        "description": "Dusk in Kansas City, and the lamps are on over the counter. The cook chops the dark, crusty ends of a brisket into cubes, and every chop makes the whole queue nod. Every tray makes it move up one step, all together. The smallest one cannot see over the edge, so the cook leans across and hands a cube down. And everybody who has had some goes round the back and stands in line again. "
                       "#kansascity #burntends #barbecue #missouri #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_graniteshade': pk.make_ramp(['#1A2044', '#3E3E6C', '#6C6296', '#A08CB0', '#CEB8C2', '#F2E6DC']),
    'mo_brisketglaze': pk.make_ramp(['#140808', '#3A120E', '#741E12', '#B24A20', '#EC9850', '#FFE8C0']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'mo_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'mo_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'mo_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'mo_castiron': pk.make_ramp(['#0E1016', '#22262C', '#42464A', '#72746E', '#ACA898', '#ECE6D2']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_counterlamp': pk.make_ramp(['#3A1E28', '#7C4632', '#BE8248', '#ECC27C', '#FEECBC', '#FFFEF0']),
    'mo_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'mo_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'mo_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'mo_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'mo_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'mo_wintersea': pk.make_ramp(['#15272F', '#2A444A', '#456868', '#76978C', '#B0C8B6', '#EEF0E0']),
    'mo_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('mo_wintersea',)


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
            im[on] = colours(name, whole(self.step, 2))[on]


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan, in the rows of the face version; the art version stands UP rows higher
UP = {False: 0, True: 10}
SKY = 'mo_graniteshade'
FOOT = 62                                                                     # the row of the shoes
TOP, EDGE = 48, 56                                                            # the first row of the counter's top, the row of its front edge
WALL, END = 25, 27                                                            # the last column of the stand's back wall, and of the counter


# ---- the dusk, the street and the stand
def sky(T, u):
    T.put(YY >= 0, SKY, whole(np.interp(YY + u, (0, 12, 25, 31, 37, 42), (.2, .5, 1.2, 2.6, 4.2, 5.4)), 4))


def street(T, u):
    if u:                                                                    # the art version: taller houses behind, a few windows lit
        for x0, x1, y in ((0, 9, 9), (10, 17, 12), (24, 32, 10), (33, 40, 5), (41, 50, 8), (51, 57, 3), (58, 63, 7)):
            T.put(box(x0, y, x1, 30), SKY, 2.4)
            T.put(box(x0, y, x1, y), SKY, 3.0)
            T.put(box(x1, y + 1, x1, 30), SKY, 1.8)
        for x, y in ((14, 4), (21, 6), (30, 3)):
            T.dot(x, y, SKY, 5.0)
        for x, y in ((3, 12), (26, 13), (35, 8), (38, 12), (44, 11), (53, 6), (55, 10), (61, 11)):
            T.put(box(x, y, x, y + 1), 'mo_lamp', 6.4)
    for x0, x1, y in ((26, 34, 41), (35, 45, 39), (46, 53, 42), (54, 63, 40)):   # the houses over the street, flat in the haze
        T.put(box(x0, y - u, x1, 57 - u), SKY, 4.6)
        T.put(box(x0, y - u, x1, y - u), SKY, 5.2)
    T.put(box(0, 58 - u, 63, 63), SKY, 3.2)
    T.put(box(0, 58 - u, 63, 58 - u), SKY, 3.8)
    for x in (38, 56):                                                       # the lamps on the pavement
        q = np.hypot((XX - x) / 9.0, (YY - 62 + u) / 3.4)
        T.lift((q < 1) & (YY > 58 - u), .5)
        T.lift((q < .6) & (YY > 58 - u), .5)
    if u:
        T.put(box(0, 59, 63, 59), SKY, 4.4)
        T.put(box(0, 60, 63, 63), SKY, 1.6)
        T.put(box(0, 60, 63, 60), SKY, 1.0)


def canopy(T, u):
    y = 26 - u
    T.put(box(0, y, 63, y), 'mo_brick', 5.0)
    T.put(box(0, y + 1, 63, y + 1), 'mo_brick', 3.4)
    T.put(box(0, y + 2, 63, y + 2), 'mo_brick', 1.2)


def lamp(T, x, u):
    y = 29 - u
    T.put(box(x, y, x, y), 'mo_steel', 1.0)
    for j, row in enumerate(['..k..', '.kKk.', 'kKkkk', 'LWWWL', '.LWL.']):
        T.sprite([row], x - 2, y + 1 + j, {'k': ('mo_paint_blue', 2.0), 'K': ('mo_paint_blue', 4.6), 'L': ('mo_lamp', 7.6), 'W': ('mo_lamp', 9.4)})


def stand(T, u):
    T.put(box(0, 29 - u, WALL, TOP - u), 'mo_counterlamp', whole(6.4 + 1.4 * np.clip(1 - np.hypot(XX - 21, YY - 36 + u) / 14, 0, .8), 2))
    T.put(box(WALL, 29 - u, WALL, EDGE - u), 'mo_darkwood', 5.0)
    T.put(box(WALL + 1, 29 - u, WALL + 1, EDGE - u), 'mo_darkwood', 3.0)


def counter(T, u):
    T.put(box(0, TOP - u, END, EDGE - 1 - u), 'mo_steel', 6.0)
    T.put(box(0, EDGE - u, END, EDGE - u), 'mo_steel', 8.0)
    T.put(box(0, EDGE + 1 - u, END - 1, FOOT - u), 'mo_darkwood', 3.0)
    T.put(box(0, EDGE + 1 - u, END - 1, EDGE + 1 - u), 'mo_darkwood', 1.8)
    # the block: pale end grain, hollowed by years of work, thick, on the counter's inner end
    T.put(box(0, TOP - u, 19, EDGE - 1 - u), 'mo_honeywood', 8.0)
    T.put(box(1, TOP + 1 - u, 17, EDGE - 2 - u), 'mo_honeywood', 7.4)
    T.put(box(0, EDGE - u, 19, EDGE - u), 'mo_honeywood', 8.6)
    T.put(box(0, EDGE + 1 - u, 19, EDGE + 3 - u), 'mo_honeywood', 6.8)
    for x in (4, 9, 14):
        T.put(box(x, EDGE + 1 - u, x, EDGE + 3 - u), 'mo_honeywood', 6.0)
    T.put(box(0, EDGE + 4 - u, 19, EDGE + 4 - u), 'mo_darkwood', 1.2)


# ---- the meat
MEAT = {'k': ('mo_brisketglaze', 1.8), 'K': ('mo_brisketglaze', 2.8), 'r': ('mo_brisketglaze', 5.0), 'R': ('mo_brisketglaze', 5.8), 'g': ('mo_brisketglaze', 7.8)}
LOAF = ['.KKKKKr..', 'KKKKggRr.', 'kKKKKKRRr', '.kkkkkrr.']                   # a dark crust, one spot of glaze, and one end cut open
CUBE = {3: ['ggk', 'RRk', 'rrk'], 2: ['gk', 'Rk']}                              # as wide as high: a glazed top, the red-brown front, the dark side


def cube(T, x, foot, kind=3):
    T.sprite(CUBE[kind], x, foot, MEAT)


# ---- the chopper: a broad blade with its grip along the back, so that it has an edge below and no point
STEEL = {'h': ('mo_darkwood', 2.0), 'b': ('mo_steel', 4.4), 'B': ('mo_steel', 5.4), 'L': ('mo_steel', 9.0)}


def chopper(T, x, foot):
    T.sprite(['.hhhh', 'bBBBb', 'LLLLL'], x, foot, STEEL)


def lying(T, x, foot):
    T.sprite(['LLLLLhh', 'bbbbb..'], x, foot, STEEL)


def tray(T, x, foot, full):
    # the inside of its back wall first: without it an empty tray is a grin
    T.sprite(['.vvvv.'], x, foot - 1, {'v': ('mo_paint_cream', 6.8)})
    if full:                                                                 # a small heap, one on top
        cube(T, x + 1, foot - 1, 2)
        cube(T, x + 3, foot - 1, 2)
        cube(T, x + 2, foot - 3, 2)
    T.sprite(['w....w', '.wwww.'], x, foot, {'w': ('mo_paint_cream', 8.4)})


# ---- arms: two bones of one length
ARMS = []


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


# ---- the cook
SHIRT = 'mo_wintersea'
COOK = {'s': ('mo_skincoffee', 4.8), 'm': ('mo_skincoffee', 3.8), 'n': ('mo_skincoffee', 5.6), 'k': ('mo_skincoffee', 4.0), 'o': ('mo_skincoffee', 4.4), 'e': ('mo_hair', 0), 'b': ('mo_paint_blue', 4.6), 'B': ('mo_paint_blue', 6.4), 'd': ('mo_paint_blue', 3.0),
        'q': (SHIRT, 5.0), 'Q': (SHIRT, 4.0), 'a': (SHIRT, 6.0), 'z': ('mo_castiron', 1.8)}
FRONT = ['.bbbbb..', 'bbbbbbb.', 'bbbBBBbd', 'bssssssd', 'sesssesd', 'sssnsss.', 'ssmmmss.', '.sssss..', '..kkk...']
SIDE = ['.bbbbb..', 'bbbbbbb.', 'bbbbBBB.', 'bbBBsss.', 'dbskses.', 'ddsssssn', 'd.ssmms.', '..sssss.', '..kkk...']
BODY = ['..qsssq..', '.qqzqzqq.', 'qqzzzzzqq', 'qqzzzzzqq', 'qqzzzzzqq', 'qqzzzzzqq', 'qqzzzzzqq']
HEAD_AT, BODY_AT = (9, 41), (8, 42)                                            # the head's first column and the row of the neck; first column and row of the shoulders
SHOULDER, BONE = {'l': (9.0, 43.5), 'r': (15.0, 43.5)}, 4.0
HAND = {'fist': ['sss', 'sss'], 'flat': ['ss.', 'sss'], 'push': ['.ss', 'sss'], 'pinch': ['ss.', '.ss']}


def cook(T, u, look, lean):
    for j, row in enumerate(BODY):
        T.sprite([row], BODY_AT[0] + int(round(lean * (1 - j / 9))), BODY_AT[1] + j + (lean > 2) - u, COOK)
    T.sprite(SIDE if look == 'right' else FRONT, HEAD_AT[0] + lean, HEAD_AT[1] + (lean > 2) - u, COOK)


def cook_arm(T, u, w, wrist, hand, lean):
    """A sleeve rolled to the elbow, a bare forearm, and a hand wider than the wrist."""
    a = SHOULDER[w][0] + lean, SHOULDER[w][1] + (lean > 2)
    e = joint(a, wrist, 1 if w == 'l' else -1, BONE)
    ARMS.append(('cook', w, a, e, wrist))
    up = lambda q: (q[0], q[1] - u)
    upper, fore = along(up(a), up(e), 1.1), along(up(e), up(wrist), .75)
    on = upper | fore
    rim = np.zeros_like(on)
    rim[:, 1:] |= on[:, :-1]
    rim[:, :-1] |= on[:, 1:]
    T.put(rim & ~on & (T.name == T.index(SHIRT)), SHIRT, 3.4)                # a darker line only where sleeve lies on shirt
    T.put(fore, *COOK['s'])
    T.put(upper, *COOK['a'])
    T.sprite(HAND[hand], int(np.floor(wrist[0] + .5)) - 1, int(np.floor(wrist[1] + .5)) + 1 - u, COOK)


# ---- the queue: four people from the side, looking left
WHO = {'old': dict(s=('mo_skinolive', 5.0), m=('mo_skinolive', 4.0), n=('mo_skinolive', 5.8), k=('mo_skinolive', 4.0), h=('mo_hair', 8.6), H=('mo_hair', 7.6), c=('mo_mustard', 5.0), C=('mo_mustard', 4.0), a=('mo_mustard', 5.8), t=('mo_darkwood', 4.6), f=('mo_darkwood', 3.0)),
       'tall': dict(s=('mo_skinumber', 5.2), m=('mo_skinumber', 4.3), n=('mo_skinumber', 6.0), k=('mo_skinumber', 4.4), h=('mo_hair', .6), H=('mo_hair', 2.0), c=('mo_cloth_plum', 5.2), C=('mo_cloth_plum', 4.4), a=('mo_cloth_plum', 6.0), t=('mo_denim', 3.6), f=('mo_brick', 2.6)),
       'bob': dict(s=('mo_skinlight', 5.6), m=('mo_skinlight', 4.6), n=('mo_skinlight', 6.4), k=('mo_skinlight', 4.6), h=('mo_hair', 1.4), H=('mo_hair', 3.0), c=('mo_shirtblue', 4.4), C=('mo_shirtblue', 3.4), a=('mo_shirtblue', 5.2), t=('mo_steel', 4.4), f=('mo_steel', 3.0)),
       'kid': dict(s=('mo_skinchestnut', 5.4), m=('mo_skinchestnut', 4.4), n=('mo_skinchestnut', 6.0), k=('mo_skinchestnut', 4.6), h=('mo_hair', 3.0), H=('mo_hair', 4.4), c=('mo_cloth_green', 5.6), C=('mo_cloth_green', 4.6), a=('mo_cloth_green', 6.4), t=('mo_denim', 4.2), f=('mo_denim', 6.0))}
for v in WHO.values():
    v['e'] = ('mo_hair', 0)
HEADS = {'old': ['..hhhh.', '.shhhhh', '.ssshhh', '.sessHh', 'nsssks.', '.smmsH.', '.sssss.'],
         'tall': ['...hhh.', '...hHh.', '..hhhh.', '.hhhhhh', '.ssshhh', '.sesshh', 'nssssh.', '.smmss.', '.sssss.'],
         'bob': ['..hhhh.', '.hhHhhh', '.ssshhh', '.sesshh', 'nssshhh', '.smmshh', '.sssshh'],
         'kid': ['..hhhh.', '.hHhhhh', '.sssHhh', '.sesshh', 'nssshh.', '.smmss.', '.ssss..']}
TRUNK = {'old': ['..cccc.', '.ccccCC', 'cccccCC', 'cccccCC', 'cccccCC', '.ccccCC'],
         'tall': ['..ccc..', '.ccccC.', '.ccccC.', '.ccccC.', '.ccccC.', '.cccCC.', '.ccccC.'],
         'bob': ['..ccc..', '.ccccC.', '.ccccC.', '.ccccC.', '.ccccC.'],
         'kid': ['..ccc..', '.ccccC.', '.ccccC.', '.ccccC.']}
LEGS = {'old': 5, 'tall': 6, 'bob': 5, 'kid': 3}
BONES = {'old': 3.3, 'tall': 3.6, 'bob': 3.1, 'kid': 2.4}


def legs(T, C, x, foot, n, step):
    """n rows with the shoe; step 0: together, 1: the near leg ahead, 2: the far one ahead."""
    for j in range(n):
        t = j / max(1, n - 1)
        for near in (False, True):
            d = {0: (0, 0), 1: (-2, 2), 2: (2, -2)}[step][near] * t
            c = (2 if near else 4) if step == 0 else 3
            y = foot - n + 1 + j
            X = int(round(x + c + d))
            tone = C['t'][0], C['t'][1] - (0 if near else .8)
            if j == n - 1:
                T.put(box(X - 1, y, X + 1 if step else X + (not near), y), *C['f'])
            else:
                T.put(box(X, y, X + 1, y), *tone)


def person(T, who, x, foot, step=0, nod=0, arm='rest', hold=False):
    C = WHO[who]
    n, m, b = LEGS[who], len(TRUNK[who]), BONES[who]
    hem = foot - n
    top = hem - m + 1
    legs(T, C, x, foot, n, step)
    T.sprite(TRUNK[who], x, hem, C)
    T.sprite(HEADS[who], x, top - 1 + nod, C)
    a = x + 3.4, top + 1.0
    side, bare = -1, True
    if arm == 'rest':                                                        # the old man and the one in blue: a hand in the coat pocket; the tall one: a hand on the strap of her bag; the child: a hand before the chest
        c = {'old': (x + 1.8, hem - .4), 'bob': (x + 1.8, hem - .6), 'tall': (x + 1.6, top + 2.4), 'kid': (x + 1.2, top + 1.8)}[who]
        bare = who in ('tall', 'kid')
    elif arm == 'mouth':
        c = x + .4, top + .2
    else:
        c = arm
    e = joint(a, c, side, b)
    ARMS.append((who, 'n', a, e, c))
    T.put((along(a, e, .75) | along(e, c, .75)) & (YY <= hem), *C['a'])
    if bare:
        T.put(along(c, c, .8), *C['s'])
    if hold:
        T.sprite(CUBE[2], x - 1, top, MEAT)


# ---- what happens: four rounds of eight poses, one for each in the queue; pose 0 is the fifth of a round
ORDER = ('old', 'tall', 'kid', 'bob')
PLACE, GAP = 30, 9
WALK = {6: (-2, 1), 7: (-5, 2), 0: (1, 1), 1: (0, 0)}                          # the step they all take: columns from the place, legs
BACK = {2: (3, 1), 3: (2, 2), 4: (0, 0), 5: (0, 0)}                            # and who has eaten comes back at the end
LEAN = {12: 2, 13: 0, 15: 1, 16: 3, 21: 0}                                # how far the cook leans across for the child
LOOKS = {0: 'right', 1: 'right', 2: 'down', 3: 'down', 4: 'right', 5: 'right', 6: 'right', 7: 'right'}


def steam(T, u, p):
    """One soft joined wisp from the meat up the back wall, paler as it rises."""
    for y in range(35, TOP):
        x = int(round(3.6 + 1.1 * np.sin(y / 2.6 + p * np.pi / 8)))
        T.lift(box(x, y - u, x + 1, y - u), 1.0 if y > 40 else .5)


def scene(p, art):
    p %= BEATS
    n, r = divmod((p + 4) % BEATS, 8)
    u = UP[art]
    T = Tones()
    sky(T, u)
    street(T, u)
    first = ORDER[n]
    if r == 7:                                                               # who has been served goes off behind the post, and is gone in the next pose
        person(T, first, PLACE + WALK[7][0] + (first == 'kid'), FOOT - 1 - u, 2)
    stand(T, u)
    steam(T, u, p)
    canopy(T, u)
    for x in (21, 38, 56):
        lamp(T, x, u)
    kid = first == 'kid'
    lean = at_pose(LEAN, p) if kid or p in (20, 21, 22) else {4: 1, 5: 2, 6: 2, 7: 2, 0: 2}.get(r, 0)
    cook(T, u, LOOKS[r], lean)
    counter(T, u)
    T.sprite(LOAF, 1, 52 - u, MEAT)
    cube(T, 10, 55 - u)                                                      # three lie loose: two touching, one apart
    cube(T, 13, 54 - u)
    cube(T, 15, 50 - u)
    # the giving hand, and the tray
    wrist, hand = {0: ((21, 49), 'flat'), 1: ((19, 49.5), 'push'), 2: ((19, 49.5), 'push'), 3: ((19, 49.5), 'push'), 4: ((20, 49.5), 'push'), 5: ((21, 49.5), 'push'), 6: ((21, 49), 'flat'), 7: ((21, 49), 'flat')}[r]
    if kid and r > 2:
        wrist, hand = {3: (19, 49), 4: (23, 49), 5: (24, 49), 6: (24, 49), 7: (24, 49)}[r], 'pinch'
    tx = {1: 20, 2: 20, 3: 20, 4: 21, 5: 22, 6: 22}.get(r)
    if tx and not kid:
        tray(T, tx, 53 - u, r > 2)
    cook_arm(T, u, 'r', wrist, hand, lean)
    if kid and 2 < r < 6:
        cube(T, wrist[0] + 2, wrist[1] + 3 - u, 2)
    if r in (1, 2):                                                          # straight down at the cut end, and what comes off lies beside the blade
        y = {1: 44, 2: 48}[r]
        if r == 2:
            cube(T, 12, 50 - u)
        cook_arm(T, u, 'l', (10, y), 'fist', lean)
        chopper(T, 8, y + 3 - u)
        T.sprite(HAND['fist'], 9, y + 1 - u, COOK)
    else:
        lying(T, 1, 55 - u)
        cook_arm(T, u, 'l', (12, 49), 'flat', lean)
    # the queue
    for i, who in enumerate(ORDER):
        k = (i - n) % 4
        if k == 0 and r == 7:
            continue
        dx, step = WALK.get(r, (0, 0))
        arm, hold = 'rest', False
        if k == 3 and r < 6:
            if r < 2:
                continue
            dx, step = BACK[r]
            hold = r < 5
            arm = 'mouth' if hold else 'rest'
        x = PLACE + GAP * k + dx
        if k == 0 and r in (5, 6):
            arm = (28.4 if r == 5 else 27.4, 52 - u)
        if k == 0 and who == 'kid' and r in (4, 5, 6):
            x -= 2 * (r == 5)
            arm = {4: (30, 54 - u), 5: (28, 53.7 - u), 6: 'mouth'}[r]
            hold = r == 6
        person(T, who, x, FOOT - u, step, int(r == 2), arm, hold)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'burnt ends')


if __name__ == '__main__':
    skies = {'the dusk over the counter': [(y, pk.shade(SKY, s)) for y, s in ((0, .2), (12, .5), (25, 1.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
