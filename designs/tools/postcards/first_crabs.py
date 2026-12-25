"""first-crabs: at a long table on a dock at evening an old hand opens a steamed crab in five quick moves, and the visitor beside her taps, pulls, squirts a neighbour and at last holds up one tiny white crumb; for the Maryland series, held for spring 2029, on a 64x64 LED panel.

The picture. Three people sit side by side on the far side of a table covered with brown paper, the dock's boards and the dark water behind them, a low shore and the last light on the horizon, warm bulbs on a cord from a post. On the left a woman of about seventy with short white hair, in a sea-green blouse, a basket of whole crabs at her elbow; in the middle a fair-haired man in a mustard shirt with a small wooden mallet; on the right the neighbour, black hair, a pale blue-white shirt. One whole orange-red crab lies before each of the first two.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses, two poses to a beat). She opens hers without looking down, one move to a beat, and each leaves something on the paper: a claw to the left, a claw to the right, the top shell, which she lays down upside down as a dish, the body in two halves, the white meat in the dish. He comes a beat behind: a tap, and nothing; a tap, and nothing; he lays the mallet down and pulls, and one thin arc of water goes to the neighbour's cheek. The neighbour shuts both eyes and wipes the cheek with the hand on that side; he digs on, and then his hand goes up with one white crumb in it. She lifts a hand, the neighbour claps.

How the loop closes. She slides her heap over to him. He lays his crumb on top of it with great care and passes the whole shell on to the one he splashed, who eats it during the next round and pushes the empty shell aside, out of the picture at the right, just before the next splash. She sweeps the pieces off the paper into the pail under the table's edge, he sweeps his over the same edge, and two whole crabs come out of the basket: first his, then hers. The pail is seen in the art version only; on the face the table's front edge lies below the picture.

The face. The light text pair stands on the deep end of the dusk, plain and unchanging; the cord is in the picture only at its two ends, left of column 16 and right of column 48, so that no bulb comes near a digit. The hair begins at row 31 and the crumb is held up at row 28, before the dark shore, where so small a thing is seen: two pixels by two, the whitest in the picture. The art version lifts people and table by eight rows and hangs the whole cord with six bulbs.

Keeping three pairs of sleeves apart. Every arm is two bones of one length, and nobody's sleeve comes nearer than two columns to the next person's in any pose. Where a hand has to go toward a neighbour the elbow is tucked in before the body; while the shell goes by in front of him his idle hand lies on his knee.

Facts, each from a page that was read. Maryland Office of Tourism, on crab houses: tables covered with brown paper, and wooden mallets. The same office's Fish and Hunt Maryland pages, on picking a steamed crab: claws and legs come off first, then apron and top shell, the body is cut up and the meat picked out; a little mallet, there called a knocker, is for the claws. Maryland Department of Natural Resources: the season opens on the first of April; hard crabs must measure five inches across from April to the middle of July; the largest reach about nine. National Oceanic and Atmospheric Administration, Chesapeake Bay office: blue crabs leave their winter burrows when the water reaches 50 degrees Fahrenheit, in 2024 by the middle of March.

Sizes. The people are drawn at about 43 px to the metre (a head of ten rows). A crab of five inches would be 5 to 6 px across at that scale; it is drawn 10 px across the points, not quite twice its size, because below that it has no claws and no legs.

Where it departs from them. Both claws are pulled and the shell is broken by hand, without the knife that the pages mention. The apron and the cleaning of the body are left out. The visitor taps the shell and not a claw, which is why nothing happens.

New here: `CRAB` in seven states (whole, one claw, none, open, halves with and without meat), `dish` (the upturned shell with its heap), `HER_L` to `N_R` (a wrist and the shape of the hand for every pose), an elbow that can be tucked in, and `squirt`. No new ramp.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'first-crabs'
FRAMES, SPEED = 48, 200
META = {"title": "The Crab Lesson", "category": "creative",
        "description": "Evening on a dock in Maryland, warm bulbs on a string and a long table covered with paper. An old hand opens a steamed blue crab in five quick moves and heaps the white meat in its shell. The visitor beside her taps, taps again, pulls, and squirts his neighbour on the cheek. At last he holds up one tiny white crumb in triumph, and lays it on top of her heap for the one he splashed. "
                       "#maryland #bluecrab #dock #evening #pixelart"}
# the series' text pair for deep skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'md_crabred': pk.make_ramp(['#521410', '#982410', '#DA4418', '#F67A38', '#FFB47A', '#FFECD0']),
    'md_dawnriver': pk.make_ramp(['#1C2A44', '#36466A', '#6E6E90', '#C08A94', '#F8BE88', '#FFF0C0']),
    'md_moonwood': pk.make_ramp(['#0A1430', '#14284C', '#28486A', '#527C90', '#98BCBC', '#E4F2E4']),
    'md_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_fossilpale': pk.make_ramp(['#544840', '#8C7A66', '#C2AE8E', '#E4D6B6', '#F8F0DA', '#FFFEF6']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'md_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'md_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'md_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'md_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('md_dawnriver', 'md_moonwood')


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
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in the rows of the face version; the art version lifts people, table and crabs by LIFT rows
LIFT = {False: 0, True: 8}
EDGE = 51                                                                     # back edge of the table
FRONT = 64                                                                    # its front edge: out of the picture on the face, in it on the art version
START = 4                                                                     # the pose the loop is shown from
AIR = 'md_dawnriver'
SHE, HE, THIRD = 14, 35, 57                                                   # the column in the middle of each of the three
BONE = {'she': 7.0, 'he': 7.0, 'third': 6.0}                                  # the length of one bone of an arm, in pixels


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- evening over the water
def air(T, p, art):
    h = 27 if not art else 18                                                 # the row where the far shore begins
    stops = ((0, .1), (12, .5), (21, 1.0), (23, 1.4), (24, 2.6), (26, 5.0)) if not art else ((0, .2), (6, 1.0), (11, 2.6), (17, 5.4))
    T.put(YY < h, AIR, whole(np.interp(YY, *zip(*stops)), 4))
    # the far shore, low and dark, and the water, which carries the last light only near it
    T.put(YY >= h, AIR, whole(np.interp(YY - h, (3, 6, 12, 22), (3.0, 1.6, .7, .2)), 4))
    top = h + np.round(.7 * np.sin(XX / 5.1 + 1) + .6 * np.sin(XX / 2.3))
    T.put((YY >= top) & (YY < h + 3), 'md_moonwood', 1.6)
    for x, y, w, s, late in RIPPLES:
        x += at_pose({0: 0, 9 + late: 1, 22 + late: 0}, p)
        T.put(box(x, y + h, x + w - 1, y + h), AIR, s)


RIPPLES = ((24, 5, 5, 4.2, 0), (5, 6, 3, 3.8, 3), (46, 5, 4, 4.0, 5), (22, 9, 4, 3.2, 2), (47, 11, 3, 3.0, 1), (23, 14, 6, 2.8, 6), (0, 12, 4, 2.8, 4))


def bulb(T, x, y):
    for r, by in ((3.3, .5), (2.1, .7)):
        T.lift((np.hypot(XX - x - .5, YY - y - .5) <= r) & (T.name == T.index(AIR)), by)
    T.dot(x, y - 1, 'md_darkwood', 1.0)
    T.put(box(x, y, x + 1, y + 1), 'md_lamp', 8.6)
    T.dot(x, y, 'md_lamp', 9.8)
    T.dot(x + 1, y + 1, 'md_lamp', 7.0)


def cord(T, x0, x1, y):
    """A thin dark cord whose row at column x is y(x)."""
    for x in range(x0, x1 + 1):
        T.dot(x, y(x), 'md_moonwood', .4)


def dock(T, art):
    up = LIFT[art]
    T.put(box(0, 47 - up, 63, EDGE), 'md_elmbark', 3.0)
    T.put(box(0, 47 - up, 63, 47 - up), 'md_elmbark', 4.6)
    T.put(box(0, 49 - up, 63, 49 - up), 'md_elmbark', 2.2)
    if art:
        T.put(box(0, 6, 1, 46), 'md_darkwood', 1.6)
        T.put(box(0, 6, 0, 46), 'md_darkwood', 2.6)
        def y(x): return 7 + 7.0 * (1 - ((x - 34) / 32.0) ** 2) - .05 * (x - 2)
        cord(T, 1, 63, y)
        for x in (8, 17, 29, 38, 54, 61):
            bulb(T, x, int(round(y(x))) + 2)
    else:
        T.put(box(0, 8, 1, 46), 'md_darkwood', 1.6)
        T.put(box(0, 8, 0, 46), 'md_darkwood', 2.6)
        def left(x): return 9 + 1.4 * np.sin((x - 2) / 4.5) - .045 * (x - 2) ** 2
        def right(x): return 13 - 13 * ((63 - x) / 14.0) ** 1.5
        cord(T, 1, 15, left)
        cord(T, 49, 63, right)
        for x, f in ((5, left), (11, left), (52, right), (59, right)):
            bulb(T, x, int(round(f(x))) + 2)


def table(T, art):
    up = LIFT[art]
    e, f = EDGE - up, FRONT - up
    T.put(YY >= e, 'md_honeywood', 3.4)
    wob = np.round(.6 * np.sin(XX / 7.0) + .4 * np.sin(XX / 2.9 + 1))
    T.put((YY >= e + 1), 'md_fossilpale', whole(3.6 - .03 * abs(XX - 30) - .04 * (YY - e), 2))
    T.put((YY == e + 1), 'md_fossilpale', 5.0)
    T.put((np.abs(XX - 29 - (YY - e) * .12) < .5) & (YY > e + 1), 'md_fossilpale', 3.6)   # one fold where two lengths of paper meet
    if art:                                                                   # the paper hangs a little over the front, then the board, then the shade under the table
        T.put(YY >= f, 'md_fossilpale', 3.2)
        T.put(YY >= f + 1 + wob, 'md_honeywood', 2.4)
        T.put(YY >= f + 3, 'md_elmbark', 1.0)
        T.put((YY >= 62), 'md_elmbark', 2.6)
        T.put((YY == 62), 'md_elmbark', 3.4)
        T.sprite(['vvvvvvvvvvv', 'gddddddddds', 'ggggggggsss', '.gggggssss.', '.gggggssss.'], 20, 63, {'v': ('md_steel', 7.0), 'd': ('md_steel', 1.0), 'g': ('md_steel', 5.4), 's': ('md_steel', 4.0)})


# ---- the crab and what comes of it
CRAB = {'r': ('md_crabred', 4.8), 'R': ('md_crabred', 6.0), 'd': ('md_crabred', 3.0), 'c': ('md_crabred', 5.4), 'C': ('md_crabred', 7.4), 'l': ('md_crabred', 3.8), 'w': ('md_paint_cream', 9.6), 'W': ('md_paint_cream', 7.6), 'q': ('md_paint_cream', 8.4), 'i': ('md_shirtblue', 10)}
WHOLE = ['.C......C.', 'CC......CC', '.c.rrrr.c.', '.crRRRRrc.', 'dRRRRRRRRd', '.lrrrrrrl.', 'l.l.dd.l.l']
NO_LEFT = ['........C.', '........CC', '...rrrr.c.', '..rRRRRrc.'] + WHOLE[4:]
NO_CLAWS = ['...rrrr...', '..rRRRRr..'] + WHOLE[4:]
OPEN = ['..wwrrww..', '.wwwrrwww.', 'dwwWrrWwwd'] + WHOLE[5:]
NO_RIGHT = ['.C........', 'CC........', '.c.rrrr...', '.crRRRRww.', 'dRRRRRRRwd'] + WHOLE[5:]
HALF = {'l': ['.rww.', 'drwwW', 'lrwwW', 'l.l..'], 'r': ['.wwr.', 'Wwwrd', 'Wwwrl', '..l.l'], 'L': ['.rrd.', 'drrdd', 'lrrd.', 'l.l..'], 'Z': ['.drr.', 'ddrrd', '.drrl', '..l.l']}
CLAW = {'l': ['.C.', 'CC.', '.cc'], 'r': ['.C.', '.CC', 'cc.']}
HEAP = {0: ([], '.....'), 1: ([], '.qqW.'), 2: ([], 'qqqqW'), 3: (['..qW...', '.qqqqW.'], 'qqqqW')}
ROW = 61                                                                      # the last row of a crab's legs
DISH = 54                                                                     # the row the upturned shell stands on


def put(T, rows, x, foot, up):
    T.sprite(rows, x, foot - up, CRAB)


def dish(T, x, foot, level, crumb, up):
    """Her crab's own shell, upside down, and the white meat heaped in it; last of all his crumb on top."""
    T.put(box(x + 1, foot + 1 - up, x + 5, foot + 1 - up), 'md_fossilpale', 3.0)
    h, brim = HEAP[level]
    put(T, ['d' + brim.replace('.', 'd') + 'd', '.rRRRr.'], x, foot, up)
    if h:
        put(T, h, x, foot - 2, up)
    if crumb:
        put(T, ['ii', 'ii'], x + 4, foot - len(h), up)


# what happens, pose by pose (two poses to a beat)
#   she: 0 claw, 2 claw, 4 shell, 6 halves, 8 and 10 meat; 21 a hand up; 23 pushes the shell over; 25 sweeps; 27 new crabs
DISH_X = {4: 21, 23: 24, 24: 26, 26: 33, 27: 42, 28: 47, 29: 54}
LEVEL = {4: 0, 9: 2, 11: 3}
HIS_LEVEL = {29: 3, 32: 3, 34: 2, 38: 1, 41: 0}                                # the same shell before the neighbour, eaten in the next round
AWAY = {25: (2, 2), 26: (4, 5)}                                               # what she sweeps toward the pail
GONE = {28: (-2, 2), 29: (-4, 5)}                                             # and what he does


def her_crab(T, p, up):
    x = SHE - 5
    if p < 1:
        put(T, WHOLE, x, ROW, up)
    elif p < 3:
        put(T, NO_LEFT, x, ROW, up)
    elif p < 4:
        put(T, NO_CLAWS, x, ROW, up)
    elif p < 7:
        put(T, OPEN, x, ROW, up)
    elif p < 27:
        dx, dy = AWAY.get(p, (0, 0))
        put(T, HALF['l' if p < 9 else 'L'], x - 1 + dx, ROW + dy, up)
        put(T, HALF['r' if p < 11 else 'Z'], x + 6 + dx, ROW + dy, up)
    elif p == 31:
        put(T, WHOLE, x, ROW, up)
    if 2 <= p < 27:
        dx, dy = AWAY.get(p, (0, 0))
        put(T, CLAW['l'], 5 + dx, 61 + dy, up)
        if p >= 4:
            put(T, CLAW['r'], 21 + dx, 60 + dy, up)


def his_crab(T, p, up):
    x = HE - 5
    if p < 13:
        put(T, WHOLE, x, ROW, up)
    elif p < 30:
        dx, dy = GONE.get(p, (0, 0))
        put(T, NO_RIGHT, x + dx, ROW + dy, up)
        if p >= 17:
            put(T, CLAW['r'], x + 10 + dx, ROW + dy, up)
    else:
        put(T, WHOLE, {30: 24, 31: 28}[p], ROW, up)


WOOD = {'k': ('md_darkwood', 3.0), 'K': ('md_darkwood', 5.0), 'h': ('md_darkwood', 4.0)}


def mallet(T, p, up):
    if p in (4, 6, 7, 8):                                                     # a hand above the crab
        T.sprite(['Kk.....', 'Kkh....', 'Kk.hhhh', 'Kk.....'], 35, 54 - up, WOOD)
    elif p in (5, 9):
        T.sprite(['Kk.....', 'Kkhhhhh', 'Kk.....', 'Kk.....'], 35, 57 - up, WOOD)
    elif p == 3:
        T.sprite(['Kk.....', 'Kkhhhhh', 'Kk.....'], 39, 56 - up, WOOD)
    else:
        T.put(box(43, 60 - up, 48, 60 - up), 'md_fossilpale', 3.0)
        T.sprite(['....Kk', 'hhhhKk', '....Kk'], 43, 59 - up, WOOD)


# ---- the three at the table
def ink(skin, s, hair, h, cloth, c):
    return dict(s=(skin, s), n=(skin, s + .7), m=(skin, s - 1.1), o=(skin, s - 1.8), j=(skin, s - .6), z=(skin, s - 1.8), e=('md_hair', .2), h=(hair, h), H=(hair, h - 1.1), c=(cloth, c), k=(skin, s - 1.0))


WHO = {'she': ink('md_skincoffee', 4.9, 'md_hair', 9.6, 'md_seaglaze', 5.0),
       'he': ink('md_skinlight', 5.4, 'md_straw', 4.6, 'md_mustard', 5.0),
       'third': ink('md_skinolive', 5.0, 'md_hair', .9, 'md_shirtblue', 7.6)}
# nine columns wide; the crown and the face apart, so that a face can turn under its hair. F front, R and L turned to one side
CROWN = {'she': ['..hhhhh..', '.hhhhhhh.', 'hhhhhhhhh', 'hhhssshhh'],
         'he': ['...hhhh..', '.hhhhhhh.', 'hhhhhhhhh', 'Hhhhsssss'],
         'third': ['..hhhhh..', '.hhhhhhh.', '.hhhhhhh.', '.hhhhssh.']}
FACE = {'F': ['XssssssX.', 'Xsesssesx', '.sssnsss.', '.sssssss.', '..smmms..', '..sssss..'],
        'R': ['XsssssssX', 'Xssessesx', '.sssssns.', '.sssssss.', '..ssmms..', '..sssss..'],
        'L': ['XsssssssX', 'xsesses.X', '.snsssss.', '.sssssss.', '..mmsss..', '..sssss..']}
FACE['F'][0] = 'XsssssssX'
FACE['L'][1] = 'xsessessX'
EDGES = {'she': ('H', 'H'), 'he': ('H', 's'), 'third': ('.', '.')}                 # the hair beside the temples: behind and in front


def head(T, who, x, foot, look, mood=''):
    """A head whose chin is on row `foot`. mood: z shut eyes, o an open mouth, d looking down."""
    C = dict(WHO[who])
    a, b = EDGES[who]
    face = [r.replace('X', a).replace('x', b) for r in FACE[look]]
    crown = CROWN[who]
    if look == 'L':
        crown = [r[::-1] for r in crown]
    if 'd' in mood:                                                          # looking down: a row lower, the brow higher
        face[1], face[2], face[3] = face[1].replace('e', 's'), face[1].replace('H', '.'), face[2]
    if 'z' in mood:
        face[1] = face[1].replace('e', 'z')
    if 'g' in mood:                                                          # a smile: its corners a row higher
        i = face[4].index('m')
        n = face[4].count('m')
        face[3] = ''.join('j' if k in {'F': (i - 1, i + n), 'R': (i - 1,), 'L': (i + n,)}[look] and c == 's' else c for k, c in enumerate(face[3]))
    if 'G' in mood:                                                          # proud: one corner up, and plainly
        k = face[4].index('m') + (-1 if look == 'R' else face[4].count('m'))
        face[3] = face[3][:k] + 'm' + face[3][k + 1:]
    if 'o' in mood:
        face[4] = face[4].replace('m', 'o')
    if who == 'third':
        face = [r if r[0] == '.' else '.' + r[1:8] + '.' for r in face]
    T.sprite(crown + face, x, foot, C)


def torso(T, who, mid, top, half, up):
    C = WHO[who]
    w = np.interp(YY, (top, top + 1, top + 3), (half - 3, half - 1, half))
    on = (YY >= top) & (YY <= EDGE - up) & (abs(XX - mid) <= w)
    T.put(on, C['c'][0], np.where(abs(XX - mid) > half - 2, C['c'][1] - .9, C['c'][1]))
    T.put((YY == top) & (abs(XX - mid) <= 1), *C['k'])
    T.put((YY == top + 1) & (XX == mid), *C['k'])


def joint(a, c, bone, side):
    """The elbow between shoulder a and hand c; both bones are `bone` long. Out of reach raises."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    r = float(np.hypot(dx, dy))
    if r > 2 * bone:
        raise ValueError(f'out of reach: {a} to {c} is {r:.1f}, the arm {2 * bone}')
    k = side * float(np.sqrt(bone ** 2 - r * r / 4)) / r
    return a[0] + dx / 2 - dy * k, a[1] + dy / 2 + dx * k


def stroke(a, b, w):
    """The pixels within w / 2 of the line from a to b."""
    px, py, dx, dy = XX - a[0], YY - a[1], b[0] - a[0], b[1] - a[1]
    t = np.clip((px * dx + py * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(px - t * dx, py - t * dy) <= w / 2


HANDS = {'lap': [], 'mouth': ['ssw', 'ssk', 'ss.'], 'cheek': ['.sk', 'ssk', 'ss.', 'ss.'], 'clap': ['.k', 'sk', 'sk'], 'palc': ['s.', 'ss', 'ss'], 'hold': ['.sm.', 'ssss', 'ssss'], 'flat': ['sss', 'sss'], 'grip': ['ss.', 'sss'], 'pirg': ['.ss', 'sss'], 'pinch': ['.ss', 'sss', 'ss.'], 'hcnip': ['ss.', 'sss', '.ss'],
         'up': ['.s.', 'ss.', 'sss', '.ss'], 'open': ['s.s.', 'ssss', 'ssss', '.ss.'], 'nepo': ['.s.s', 'ssss', 'ssss', '.ss.']}


def arm(T, who, a, c, side, hand, up):
    """Shoulder a, wrist c, both in face rows. side: 1 puts the elbow to the left of the way down, -1 to the right."""
    C, bone = WHO[who], BONE[who]
    if hand[0] == '<':                                                        # the elbow tucked in before the body, away from the neighbour
        side, hand = -side, hand[1:]
    e = joint(a, c, bone, side if c[1] > a[1] - 2 else -side)                     # a raised arm has its elbow outside too
    a, e, c = [(q[0], q[1] - up) for q in (a, e, c)]
    upper, fore = stroke(a, e, 2.7), stroke(e, c, 2.3)
    on = upper | fore
    edge = (shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on & (T.name == T.index(C['c'][0]))
    T.put(edge, C['c'][0], C['c'][1] - 2.0)
    T.put(on, C['c'][0], C['c'][1] + .8)
    if hand in ('mouth', 'cheek'):                                            # folded: a seam where the forearm lies over the upper arm
        T.put(shifted(fore, 1, 0) & upper & ~fore, C['c'][0], C['c'][1] - 2.0)
    rows = HANDS[hand]
    x, y = int(round(c[0])), int(round(c[1]))
    low, left = {'up': (0, 1), 'hold': (-1, 1), 'open': (0, 2), 'nepo': (0, 1), 'mouth': (-2, 0), 'cheek': (-2, 0), 'clap': (2, 0), 'palc': (2, 2)}.get(hand, (1, 1))
    T.sprite(rows, x - left, y + low, {**C, 'w': CRAB['w']})


# wrists by pose: column, row on the face, the shape of the hand
HER_L = {0: (9, 55, 'grip'), 1: (6, 54, 'grip'), 2: (7, 56, 'flat'), 3: (9, 56, 'grip'), 4: (10, 55, 'grip'), 6: (10, 56, 'grip'), 7: (8, 56, 'grip'), 8: (9, 56, 'grip'), 12: (8, 54, 'flat'),
         21: (4, 34, 'nepo'), 23: (8, 54, 'flat'), 25: (10, 56, 'flat'), 26: (12, 56, 'flat'), 27: (5, 52, 'grip'), 28: (9, 54, 'grip'), 29: (5, 52, 'grip'), 30: (6, 52, 'grip'), 31: (9, 55, 'grip')}
HER_R = {0: (19, 55, 'pirg'), 3: (20, 55, 'pirg'), 4: (19, 54, 'pirg'), 5: (20, 55, 'pirg'), 6: (18, 56, 'pirg'), 7: (20, 56, 'pirg'), 8: (16, 55, 'pinch'), 9: (20, 55, 'pinch'), 10: (17, 56, 'pinch'), 11: (20, 55, 'pinch'), 12: (18, 55, 'flat'),
         23: (22, 53, '<pirg'), 24: (24, 53, '<pirg'), 25: (18, 55, 'flat'), 28: (19, 55, 'pirg'), 29: (20, 55, 'pirg'), 30: (22, 55, '<pirg'), 31: (19, 55, 'pirg')}
HIS_L = {0: (30, 55, 'flat'), 2: (30, 56, 'grip'), 17: (31, 56, 'grip'), 21: (30, 56, 'flat'), 23: (31, 55, 'lap'), 28: (31, 55, 'flat'), 29: (30, 56, 'flat'), 30: (30, 56, 'grip')}
HIS_R = {0: (41, 55, 'flat'), 2: (42, 56, 'flat'), 3: (44, 55, 'flat'), 4: (42, 52, 'flat'), 5: (42, 55, 'flat'), 6: (42, 52, 'flat'), 9: (42, 55, 'flat'), 10: (43, 56, 'flat'), 11: (40, 55, 'pirg'), 12: (41, 54, 'pirg'), 13: (44, 52, 'pirg'), 17: (41, 56, 'pirg'), 18: (40, 56, 'pirg'), 19: (41, 55, 'pirg'), 20: (47, 40, 'hold'),
         21: (48, 33, 'hold'), 24: (47, 40, 'hold'), 25: (32, 50, 'pinch'), 26: (32, 52, 'grip'), 27: (41, 52, 'grip'), 28: (46, 53, 'grip'), 29: (41, 55, 'flat')}
N_R = {0: (61, 54, 'flat'), 10: (61, 53, 'grip'), 11: (62, 53, 'grip'), 12: (61, 54, 'flat'), 20: (60, 43, 'palc'), 22: (59, 43, 'palc'), 24: (61, 54, 'flat')}
N_L = {0: (53, 54, 'flat'), 2: (51.6, 42.6, '<mouth'), 4: (53, 54, 'flat'), 6: (51.6, 42.6, '<mouth'), 8: (53, 54, 'flat'), 17: (51.8, 42.3, '<cheek'), 19: (53, 54, 'flat'), 20: (54, 43, 'clap'), 22: (55, 43, 'clap'), 24: (53, 54, 'flat'), 27: (56, 54, 'flat'), 29: (53, 54, 'flat')}
HER_LOOK = {0: 'F', 4: 'R', 9: 'F', 13: 'R', 27: 'F'}
HIS_LOOK = {0: 'L', 3: 'F', 7: 'L', 8: 'F', 14: 'R', 17: 'F', 23: 'L', 24: 'F', 26: 'R', 29: 'L'}
N_LOOK = {0: 'F', 2: 'L', 4: 'F', 6: 'L', 8: 'F', 13: 'L', 30: 'F'}
HER_MOOD, HIS_MOOD = {0: '', 21: 'G', 24: 'zg', 25: 'g', 27: ''}, {0: '', 4: 'd', 7: '', 8: 'd', 10: 'd', 13: 'o', 17: 'd', 20: 'G', 24: 'dg', 26: 'g', 30: ''}
N_MOOD = {0: '', 15: 'z', 19: '', 20: 'g', 30: ''}


def squirt(T, p, up):
    """One thin arc of water from the joint of the claw to the neighbour's cheek, then two drops off it."""
    path = ((40, 55), (41, 54), (42, 50), (42, 49), (42, 47), (43, 45), (44, 43), (45, 42), (46, 41), (46, 40), (47, 39), (48, 38), (49, 37), (50, 37), (51, 37), (52, 38))
    for x, y in {13: path[:8], 14: path[3:]}.get(p, ()):
        T.dot(x, y - up, 'md_shirtblue', 8.0)
    if 14 <= p < 17:
        T.put(box(53, 38 - up, 54, 38 - up), 'md_shirtblue', 7.6)
        T.dot(53, 39 - up, 'md_shirtblue', 6.6)
    if p in (15, 16):
        T.dot(51, 41 - up + 2 * (p - 15), 'md_shirtblue', 7.0)


def basket(T, up):
    """A round basket of thin slats at her elbow, whole crabs in it."""
    put(T, ['.C..C...', 'CC..CC.C', '.crrcrrc', 'rRRRdRRr'], 0, 52, up)
    B = {'v': ('md_honeywood', 7.0), 'a': ('md_honeywood', 5.4), 'b': ('md_honeywood', 4.2), 'd': ('md_honeywood', 3.0)}
    T.sprite(['vvvvvvv', 'aabaabd', 'ddddddd', 'abaabad', 'abaaba.'], 0, 57 - up, B)


def scene(p, art):
    p = (p + START) % BEATS
    up = LIFT[art]
    T = Tones()
    air(T, p, art)
    dock(T, art)
    torso(T, 'she', SHE, 40 - up, 7, up)
    torso(T, 'he', HE, 40 - up, 7, up)
    torso(T, 'third', THIRD, 40 - up, 5, up)
    nod = 1 if p == 24 else 0
    head(T, 'she', SHE - 4, 40 - up + nod, at_pose(HER_LOOK, p), at_pose(HER_MOOD, p))
    head(T, 'he', HE - 4, 40 - up, at_pose(HIS_LOOK, p), at_pose(HIS_MOOD, p))
    head(T, 'third', THIRD - 4, 40 - up, at_pose(N_LOOK, p), at_pose(N_MOOD, p))
    under(T, p, up)
    table(T, art)
    her_crab(T, p, up)
    his_crab(T, p, up)
    basket(T, up)
    if p in (27, 28):                                                         # the first new crab, on its way to him
        put(T, WHOLE, {27: 3, 28: 13}[p], {27: 56, 28: ROW}[p], up)
    if p == 29:
        put(T, WHOLE, 19, ROW, up)
    if p == 30:                                                               # and the second, her own
        put(T, WHOLE, 4, 57, up)
    if 5 <= p:
        dish(T, at_pose(DISH_X, p), DISH + 2 * (p < 23), at_pose(LEVEL, p), p >= 25, up)
    if p < 12:
        dish(T, {10: 56, 11: 60}.get(p, 54), DISH, at_pose(HIS_LEVEL, p + 32), p < 2, up)
    if p not in (3, 4, 5, 6, 7, 8, 9):
        mallet(T, p, up)
    arms(T, p, up)
    squirt(T, p, up)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def under(T, p, up):
    """His idle hand on his knee, under the table, while the shell goes by in front of him."""
    x, y, h = at_pose(HIS_L, p)
    if h == 'lap':
        arm(T, 'he', (HE - 5.6, 42.6), (x, y), 1, h, up)


def arms(T, p, up):
    for who, mid, half, left, right in (('she', SHE, 5.6, HER_L, HER_R), ('he', HE, 5.6, HIS_L, HIS_R), ('third', THIRD, 4.0, N_L, N_R)):
        x, y, h = at_pose(left, p)
        if h != 'lap':
            arm(T, who, (mid - half, 42.6), (x, y), 1, h, up)
        if who == 'he' and 3 <= p <= 9:
            mallet(T, p, up)
        if who == 'she':
            if p == 1:
                put(T, CLAW['l'], 5, 57, up)
        x, y, h = at_pose(right, p)
        arm(T, who, (mid + half, 42.6), (x, y), -1, h, up)
        if who == 'she':
            if p == 3:
                put(T, CLAW['r'], 21, 57, up)
            if p == 4:
                put(T, ['.rRRRr.', 'dRRRRRd'], 12, 54, up)
        if who == 'he':
            if 13 <= p < 17:
                put(T, CLAW['r'], 44, 54, up)
            if 20 <= p < 25:
                cx, cy, _ = at_pose(HIS_R, p)
                put(T, ['ii', 'ii'], cx, cy - 4, up)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the crab lesson')


if __name__ == '__main__':
    skies = {'dock at late evening': [(y, pk.shade(AIR, s)) for y, s in ((0, .1), (12, .5), (21, 1.0), (25, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
