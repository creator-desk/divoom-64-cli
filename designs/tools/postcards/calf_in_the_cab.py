"""calf-in-the-cab: a newborn calf in the rancher's coat warms up by the heater on the floor of a ranch pickup in a snow squall, while the sheepdog, squeezed against the door, loses the fight for its own paw; for Nebraska, 22 March 2028, on a 64x64 LED panel.

The picture. We look into the cab from where the dash would be. The passenger's half of the dash is left away, so that the floor shows; the driver's half carries the wheel, and the heater's vent hangs at its end, low by the floor. On the right the rancher drives, a woman with grey hair under a plum hat with fleece flaps, in a green sweater, because her coat lies on the calf. On the left a black-and-white sheepdog sits upright with its shoulder against the door. Between them, on the floor, lies a red calf with a white face, the big teal coat over its back: the collar round its neck, one sleeve hanging with its cuff, the buttoned edge along the side. Behind the rear window a bale lies flat in the bed of the truck under a little snow, and the squall blows past, slanting one way.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The calf lifts its ears and looks about; the dog stares at us with half-shut eyes. The calf sniffs at the dog's paw. The dog looks down, lifts the paw and puts it 4 px further away. The calf bawls. The rancher looks down for one beat and smiles; the dog turns to the window. Then the calf lays its chin on the paw all the same and shuts its eyes; the toes stick out in front of the chin. The dog looks at it, looks up at the rancher, shuts its eyes, sinks a little with a sigh, and leaves the paw where it is.

How the loop closes. A bump in the track lifts all three by one pixel, the chin slips off, the calf is awake again with its ears up, and the dog has put its paw back where it was.

The face. The clock and the date stand on the plain dark roof of the cab with the light text pair; nothing above row 28 moves. The whole cab stands below it at the size it has on the art version, where it sits ten rows higher and shows more window, the lit floor, and the rancher's boots under the dash.

Facts, each from a page that was read. Nebraska Extension's BeefWatch: a newborn calf has a normal temperature of 101.5 to 102.5 F and needs help below 101; forced warm air, such as on the floorboard of a truck, is one way to warm it; it is never left alone with a source of heat; colostrum warms it from inside. A study of beef heifers in a journal at PubMed Central: their calves weighed 30.7 and 29.9 kg at birth and stood 67.0 and 66.6 cm at the shoulder. The Royal Kennel Club: a border collie stands 53 cm, its ears erect or semi-erect. A listing of dimensions at iSeeCars for a regular-cab pickup: shoulder room 65.2 inches, hip room 61.4, head room 41.0, leg room 41.3.

Sizes. The cab is about 60 px wide between the doors for 1.66 m, so 36 px to the metre at the seat. The calf would stand 24 px high; it lies, 25 px long and 18 px high with its head up. The dog would be 19 px at the shoulder; it sits, 23 px from paw to ear tip. The rancher's head without its hat is 9 px, 0.25 m.

Where it departs from them. Head room of 1.04 m would be 37 px; from cushion to roof there are 34 px on the art version and 28 on the face. The rancher sits lower than life: 24 px from cushion to hat. The wheel is 15 px, 0.42 m. The vent is a simple box. A real calf this cold would lie flat and still for a good while before it took an interest in anybody's paw. The seat belt is not drawn: at this size it is a dark sash.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'calf-in-the-cab'
FRAMES, SPEED = 48, 200
META = {"title": "The Passenger", "category": "creative",
        "description": "A snow squall over the Nebraska Sandhills in calving season. A newborn calf, wrapped in the rancher's own coat, warms up by the heater on the floor of the pickup, and the sheepdog has to share. It moves its paw out of reach. The calf lays its chin on it all the same. The dog looks at the rancher, sighs and leaves it there, until the next bump in the road. "
                       "#calf #ranchlife #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_hidewood': pk.make_ramp(['#140E1C', '#30202A', '#523632', '#84583E', '#C08E62', '#F4D4A4']),
    'ne_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'ne_squallblue': pk.make_ramp(['#34486C', '#5C7698', '#8CA6BE', '#B8CAD6', '#DCE6EA', '#FAFDFC']),
    'ne_cabwarm': pk.make_ramp(['#1E1426', '#46282C', '#7C4830', '#BC7C40', '#F0BA68', '#FFEEC0']),
    'ne_calfred': pk.make_ramp(['#26101E', '#582620', '#92482C', '#C47C4C', '#EAB488', '#FEE8CE']),
    'ne_sourcherry': pk.make_ramp(['#2C0A1E', '#641430', '#A02440', '#CC5264', '#F09CA0', '#FFE4DE']),
    'ne_marqueebulb': pk.make_ramp(['#4A2424', '#94501E', '#DE8C26', '#FFC04C', '#FFE698', '#FFFDE8']),
    'ne_snowstraw': pk.make_ramp(['#4C4654', '#7C6A5C', '#A48C62', '#C6AE78', '#DCCC9E', '#F4EED8']),
    'ne_calfnose': pk.make_ramp(['#2A1420', '#5C3230', '#94604E', '#C48E72', '#E4B89C', '#FBE6D4']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ne_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ne_squallblue',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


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


# ---- the plan. All rows are those of the face; the art version moves the whole cab up by LIFT rows and shows the floor with the boots
LIFT = {True: 10, False: 0}
HEAT = (41.5, 58.5)                                                           # the middle of the heater's vent


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the squall behind the glass
PALE = 'ne_snowstraw'


def bed(T, up):
    """A bale lying flat in the bed of the truck, paled by the snow in the air: level straw, two thin twines, a little snow on top."""
    y = YY + up
    on = (XX >= 19) & (XX <= 35) & (y >= 41) & (y <= 45) & ~((y == 41) & ((XX < 20) | (XX > 34)))
    straw = 4.4 + 2.4 * (vn(XX, y * 7, 4.5, 9) - .5)
    T.put(on, PALE, whole(straw, 2))
    T.put(on & np.isin(XX, (23, 31)), PALE, whole(straw - 1.2, 2))
    T.put(on & (y == 45), PALE, 3.0)
    T.put(on & (y == 41) & (XX < 35), 'ne_squallblue', 7.2)
    for x, r in ((18, 44), (36, 43)):                     # loose straws
        T.put((XX == x) & (y == r), PALE, 4.5)


FLAKES = [(int(_hash(i, 1, 5) * 64), int(_hash(i, 2, 5) * 64), i % 3) for i in range(104)]


def squall(T, up, p):
    """Pale snow light, a low hill, and flakes that all slant the same way: far ones slow, near ones faster, each a whole number of rounds a loop. The bed of the truck with a bale stands before it."""
    y = YY + up
    T.put(YY >= 0, 'ne_squallblue', whole(np.interp(y, (10, 28, 40, 46), (3.4, 4.0, 4.8, 5.4)), 4))
    hill = 40.5 - 2.2 * np.sin(XX / 11.0 + .6) - .8 * np.sin(XX / 5.0)
    T.put(y >= hill, 'ne_squallblue', 3.6)
    T.put(y >= hill + 2, 'ne_squallblue', 4.2)
    for x, r, far in FLAKES:
        go = (1, 2, 2)[far]
        fx, fy = (x - p * go * .5) % 64, (r + p * go) % 64
        T.dot(int(fx), int(fy), 'ne_squallblue', (6.0, 6.6, 7.2)[far])
        if far == 2:
            T.dot(int(fx) + 1, int(fy) - 1, 'ne_squallblue', 5.6)
    bed(T, up)


# ---- the cab, seen from where the dash would be
def warm(up, p=0):
    """How much the heater lights each pixel, 0 to 1: from the vent outward."""
    d = np.hypot((XX + .5 - HEAT[0]) / 1.25, YY + up + .5 - HEAT[1])
    return np.clip(1.08 - d / 25, 0, 1) ** 1.25 * (1 + .08 * np.sin(2 * np.pi * p / BEATS))


def cab(T, art):
    up = LIFT[art]
    y = YY + up
    top = 28 if not art else 21
    glass = (y >= top) & (y <= 45)
    back = glass & (XX >= 8) & (XX <= 55) & ~((y == top) & ((XX < 10) | (XX > 53)))
    lean = .12 * (y - 30)
    side = ((XX <= 5 - lean) | (XX >= 58 + lean)) & (y >= top) & (y <= 47)
    wall = ~(back | side)
    g = warm(up)
    grain = .5 * (vn(XX, YY, 2.2, 3) - .5)
    T.put(wall, 'ne_cabwarm', whole(np.where(y < top, np.interp(YY, (0, 12, 25, 27), (1.4, 1.8, 2.2, 2.4)), 3.0 + 2.0 * g), 2))
    door = wall & (y > 45) & ((XX < 7) | (XX > 56))                           # the doors: a panel, an armrest, a handle
    T.put(door, 'ne_cabwarm', whole(2.0 + 1.6 * g, 2))
    T.put(door & (y == 52), 'ne_cabwarm', 4.0)
    T.put(door & (y == 53), 'ne_cabwarm', 1.2)
    T.put(wall & (y > top) & shifted(back | side, 0, 1), 'ne_cabwarm', 4.6)   # sills catch the snow light
    T.put(wall & shifted(back | side, 0, -1), 'ne_cabwarm', 1.0)
    seat = (y >= 46) & (XX > 6) & (XX < 57)                                   # the bench: back, then the cushion
    T.put(seat, 'ne_hidewood', whole(3.0 + 1.4 * g, 2))
    T.put(seat & (y == 46), 'ne_hidewood', 5.4)
    T.put(seat & (y == 47), 'ne_hidewood', 4.0)
    T.put(seat & np.isin(XX, (21, 38)) & (y > 47), 'ne_hidewood', 2.2)
    T.put(seat & (y >= 57), 'ne_hidewood', whole(2.4 + 1.6 * g, 2))
    T.put(seat & (y >= 55) & (y <= 56), 'ne_hidewood', whole(4.4 + 1.4 * g, 2))
    T.put(y >= 62, 'ne_cabwarm', whole(2.0 + 4.6 * g + grain, 2))


def dash(T, up, p):
    """The driver's half of the dashboard, seen from its back; the other half is left away so that we see the floor."""
    y, g = YY + up, warm(up, p)
    on = (XX >= 41) & (y >= 57) & (y <= 63) & ~((XX == 41) & (y == 57))
    T.put(on, 'ne_cabwarm', whole(1.6 + 1.2 * g, 2))
    T.put(on & (y <= 57), 'ne_cabwarm', 3.8)
    T.put(on & (y == 63), 'ne_cabwarm', .8)


def heater(T, up, p):
    """The outlet of the heater under the end of the dash, low by the floor: a brown-grey box, three slots that glow in the middle and die away to the ends."""
    T.put(box(36, 54 - up, 41, 62 - up), 'ne_elmbark', 2.4)
    T.put(box(36, 54 - up, 41, 54 - up), 'ne_elmbark', 4.0)
    T.put(box(41, 55 - up, 41, 62 - up), 'ne_elmbark', 1.6)
    breath = .5 * (np.sin(2 * np.pi * p / BEATS) > 0)
    for r, glow in ((56, (1.0, 2.0, 1.5, .5)), (58, (3.0, 4.5, 4.0, 2.0)), (60, (1.5, 2.5, 2.0, .5))):
        for i, step in enumerate(glow):
            T.dot(36 + i, r - up, 'ne_marqueebulb', step + breath * (step > 1.5))


# ---- the calf. r red coat, R lit, d in shade, i inside of the ear, w white face, W lit, g in shade, e eye, t muzzle, T lit, n nostril, m lip, o open mouth, l closed lid
C_ = 'ne_calfred'
M_ = 'ne_calfnose'
CALF = dict(r=(C_, 3.6), R=(C_, 4.8), d=(C_, 2.4), i=(M_, 5.0), w=('ne_paint_cream', 7.2), W=('ne_paint_cream', 8.4), g=('ne_paint_cream', 5.2),
            e=('ne_hair', 0), t=(M_, 6.0), T=(M_, 6.8), n=(M_, 1.4), m=(M_, 4.4), o=(C_, 1.0), l=('ne_hair', 2.5))
FACE = {'up': ['....rRrRr....',
               '...rrRrRRr...',
               'drrrwwwwRRRRr',
               'diirwwwwWRiir',
               '.dd.ewwwe.rr.',
               '....ewwwe....',
               '....gwwwW....',
               '....gwwwW....',
               '...ttttTTT...',
               '...tnttTnT...',
               '....tttTT....'],
        'ears': ['dd..rRrRr..rr',
                 'dirrrRrRRrRiR',
                 '.dirwwwwRRiR.',
                 '..drwwwwWRr..',
                 '....ewwwe....',
                 '....ewwwe....',
                 '....gwwwW....',
                 '....gwwwW....',
                 '...ttttTTT...',
                 '...tnttTnT...',
                 '....tttTT....'],
        'sniff': ['.......rRRr.....',
                  '......wRrRRr....',
                  '.....wwwrrrrRR..',
                  '.....wwerrrdRRRr',
                  '....wwwerrrriiir',
                  '...wwwwrrrrrddd.',
                  '..Tttwwrrrrr....',
                  '.TtttwwrrRrd....',
                  '.ntttwwrrrd.....',
                  '.ttttwgrd.......',
                  '..mmtt..........'],
        'rest': ['........rRRr....',
                 '......wwRrRRr...',
                 '....wwwwwrRrrr..',
                 '..wwwwwwlrrRrr..',
                 '.TtwwwwlwrrdRRd.',
                 'TtttwwwwrrrdRRRd',
                 'ntttwwwrrrrrdiiR',
                 'ttttwwrrrrrd.dii',
                 '.mmtggddddd...d.'],
        'bawl': ['.TTtww..........',
                 'ntttwwww..rRRr..',
                 'ttttwwwwwRrRRrr.',
                 '.ooowwwwerrrrRRRr',
                 '..oooowwerrrdRRRR',
                 '..ttttwwrrrrrdiii',
                 '...tttwgrrRrrrdd.',
                 '......ggrrrrrr..',
                 '........rrrrd...']}
COAT = 'ne_cloth_teal'
# pose: head, columns and rows from its place
NOSE = {0: ('up', 0, 0), 2: ('ears', 0, 0), 3: ('up', 0, 0), 5: ('sniff', 0, 0), 9: ('sniff', -2, 0), 10: ('up', 0, 0), 12: ('bawl', 0, 0), 15: ('up', 0, 1), 17: ('rest', 0, 0), 29: ('up', 0, 1), 30: ('ears', 0, 0), 31: ('up', 0, 0)}
PLACE = {'up': (13, 55), 'ears': (13, 55), 'sniff': (12, 56), 'rest': (11, 56), 'bawl': (13, 54)}  # first column and last row of each head


def calf(T, up, p):
    """It lies along the floor on folded legs, the rancher's coat over its back, its head free."""
    b = up + (p == 28)                                                        # the bump lifts head and coat; the folded legs stay on the floor
    y, g, X = YY + up, warm(up, p), XX + .5
    body = (((X - 28) / 8.0) ** 2 + ((y + .5 - 57.5) / 6.6) ** 2 < 1) & (y <= 62)
    T.put(body, C_, whole(2.6 + 1.8 * g, 2))
    hind = (((X - 31.4) / 4.6) ** 2 + ((y + .5 - 59.5) / 3.6) ** 2 < 1) & (y <= 62)
    T.put(shifted(hind, 0, -1) | shifted(hind, -1, 0), C_, 1.2)
    T.put(hind, C_, whole(3.4 + 2.2 * g + 1.5 * np.clip((X - 32) / 3, 0, 1), 2))
    shin = (X > 25) & (X < 32) & (y >= 61) & (y <= 62)
    T.put(shin, C_, whole(4.0 + 1.6 * g, 2))
    T.put(shin & (X < 26.6), 'ne_elmbark', 2.6)
    look, dx, dy = at_pose(NOSE, p)
    head = dict(up=(20, 53), ears=(20, 53), sniff=(21, 51), rest=(20, 53), bawl=(20, 51))[look]
    neck = along((24, 57 - b), (head[0], head[1] - b), 3.6)
    T.put(neck, C_, whole(3.0 + g, 2))
    T.put(neck & ~shifted(neck, 0, 1), C_, 4.4)
    chest = (((X - 21) / 5.0) ** 2 + ((y + .5 - 57.5) / 5.0) ** 2 < 1) & (y <= 61)
    T.put(chest, C_, whole(3.0 + g - (look == 'rest'), 2))
    fore = (X > 13.4) & (X < 24) & (y >= 60) & (y <= 62)                      # the front legs, folded under and out to the left
    T.put(fore, C_, 3.6)
    T.put(fore & (y == 60), C_, 5.0)
    T.put(fore & (X < 16.6), 'ne_paint_cream', 6.2)
    T.put((X > 11.4) & (X < 14) & (y >= 61) & (y <= 62), 'ne_elmbark', 3.0)
    y = YY + b
    cover = (((X - 27.6) / 7.9) ** 2 + ((y + .5 - 57.6) / (8.0 + .8 * (p % 11 < 5))) ** 2 < 1) & (y <= 57 + (X - 22) * .12) & (X > 23.5 * (look == 'rest'))
    edge = np.clip((X - 32) / 3, 0, 1) * (y > 51)                             # the vent's light on the side next to it
    fold = np.isin(np.round(X - .5 - (y - 50) * .4), (29, 33))
    T.put(cover, COAT, whole(3.4 + .8 * g + edge, 2))
    T.put(cover & fold & (y > 50), COAT, 2.8)
    T.put(cover & ~shifted(cover, 0, 1), COAT, whole(5.0 + g, 2))
    hem = cover & ~shifted(cover, 0, -2)                                      # the front edge of the coat, with its buttons
    T.put(shifted(hem, 0, -1) & cover & ~hem, COAT, 1.6)
    T.put(hem, COAT, whole(4.6 + edge, 2))
    for x in (31, 34):
        T.dot(x, 57 - b, 'ne_paint_cream', 7.6)
    sleeve = along((29.0, 53.0 - b), (27.4, 58.6 - b), 1.7)
    T.put((shifted(sleeve, 1, 0) | shifted(sleeve, -1, 0) | shifted(sleeve, 0, 1)) & (y < 62), COAT, 1.0)
    T.put(sleeve, COAT, whole(4.4 + g, 2))
    T.put(box(25, 59 - b, 29, 60 - b), COAT, 6.0)                             # its cuff
    T.put(box(25, 58 - b, 29, 58 - b) | box(29, 59 - b, 29, 60 - b), COAT, 2.0)
    down = 2.4 * (look == 'rest') + (dx < 0)
    collar = along((22.6 + down, 49.6 + down - b), (24.4 + down, 56.0 - b), 1.7)
    T.put(shifted(collar, -1, 0) | shifted(collar, 1, 0) | shifted(collar, 0, 1), COAT, 1.0)
    T.put(collar, COAT, 6.0)
    S = Tones()
    x0, foot = PLACE[look]
    on = S.sprite(FACE[look], x0 + dx, foot + dy - b, CALF)
    ring = (shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)) & ~on
    T.put(ring & T.isa('ne_paint_cream') & (XX < 16), 'ne_hair', .8)            # white on white: a dark line parts it from the dog
    T.sprite(FACE[look], x0 + dx, foot + dy - b, CALF)


# ---- the dog: m between the toes, k black, K its shine, w white, W lit, g in shade, a amber eye, l lid, n nose
DOG = dict(k=('ne_hair', .8), K=('ne_hair', 2.2), w=('ne_paint_cream', 7.0), W=('ne_paint_cream', 8.4), g=('ne_paint_cream', 4.8), a=('ne_strawgrass', 5.6), n=('ne_hair', 0), l=('ne_hair', 0), m=('ne_hair', 3.0), c=('ne_hair', 4.6))
DHEAD = {'us': ['.K.........',
                '.kKk...kk..',
                '.kkKkkkkkkk',
                '.kkkwwkkkKk',
                '.kkkwwkkkkk',
                '.llkwwkll.k',
                '.kakwwkak..',
                '..kwwwwk...',
                '..gwnnwW...',
                '..gwnnwW...',
                '...gggw....'],
         'sigh': ['...........',
                  '.KK....kk..',
                  '.kkKkkkkkkk',
                  '.kkkwwkkkKk',
                  '.kkkwwkkkkk',
                  '.kkkwwkkk.k',
                  '.cckwwkcc..',
                  '..kwwwwk...',
                  '..gwnnwW...',
                  '..gwnnwW...',
                  '...gggw....'],
         'right': ['..K.........',
                   '..kKk.k.....',
                   '..kkKkkk....',
                   '.kkkkkkkw...',
                   '.kkkkkkakw..',
                   '.kkkkkkwwwn.',
                   '.gkkkkwwwww.',
                   '.wgkkwwwgg..',
                   '..wwwww.....'],
         'down': ['..K.........',
                  '..kKk.kk....',
                  '..kkKkkkk...',
                  '.kkkkkkkkw..',
                  '.kkkkkkkakw.',
                  '.kkkkkkkwwww',
                  '.gkkkkkwwwwn',
                  '.wgkkkggwwg.',
                  '..wwwwwg....'],
         'glass': ['.........K..',
                   '.....k.kKk..',
                   '....kkkKkk..',
                   '...wkkkkkkk.',
                   '..wkakkkkkk.',
                   '.nwwwkkkkkk.',
                   '.wwwwwkkkkg.',
                   '..ggwwwkkgw.',
                   '.....wwwww..']}
GAZE = {0: 'us', 6: 'down', 10: 'us', 14: 'glass', 18: 'down', 21: 'right', 24: 'sigh', 26: 'us'}
PAW = {0: 12, 7: 9, 8: 8, 29: 12}                                    # the first column of the paw next to the calf
HIGH = {0: 0, 7: 3, 8: 2, 9: -1, 29: 0}                                               # how far it is lifted


PAD = ['.wwg.', 'wmwmw', 'gmgmg']                                               # a paw from the front: two lines between the toes
# its outline by rows from 45: the shoulder leans on the door, the back draws in, the haunch rounds out
BACK = ((3, 10), (2, 11), (1, 12), (0, 12), (0, 12), (0, 12), (1, 12), (2, 13), (2, 14), (1, 15), (1, 15), (1, 15), (2, 14))


def dog(T, up, p):
    y = YY + up + (p == 28)
    low = 1 if 24 <= p < 28 else 0                                            # the sigh lets the chest sink
    b = up + (p == 28)
    on = np.zeros((N, N), bool)
    for i, (x0, x1) in enumerate(BACK):
        on |= (XX >= x0) & (XX <= x1) & (y == 45 + i + low * (i < 5))
    T.put(on, *DOG['k'])
    haunch = on & (y >= 52)
    T.put(haunch & ~shifted(haunch, -1, 1) & (XX > 10), *DOG['K'])
    T.put(on & ~shifted(on, 1, 1) & (y < 50), *DOG['K'])
    bib = (np.abs(XX + .5 - 8.5) < 3.4 - np.clip(y - 49, 0, 9) * .28) & (y >= 45) & (y <= 51)
    T.put(bib, *DOG['w'])
    T.put(bib & (XX < 7), *DOG['g'])
    for x0, x, h in ((6.6, 2, 0), (10.6, at_pose(PAW, p), at_pose(HIGH, p))):
        leg = along((x0, 50 - b), (x + 2.5, 56 - h - up), 1.4)
        T.put(shifted(leg, 1, 0) | shifted(leg, -1, 0) | box(x - 1, 57 - h - up, x + 5, 58 - h - up), *DOG['k'])
        T.put(leg, *DOG['w'])
        T.put(leg & ~shifted(leg, 1, 0), *DOG['g'])
        T.sprite(PAD, x, 58 - h - up, DOG)            # the paws stay on the floor in the bump
    look = at_pose(GAZE, p)
    T.sprite(DHEAD[look], 3 if look != 'glass' else 1, 45 + low - b, DOG)


# ---- the rancher: s skin, S lit, n nose, m mouth, e eye, h hat, H lit, D in shade, f and F fleece, r grey hair
S_ = 'ne_skindeep'
MAN = dict(s=(S_, 5.4), S=(S_, 6.0), n=(S_, 6.4), m=(S_, 4.6), e=('ne_hair', 0), l=(S_, 3.6), h=('ne_cloth_plum', 3.4), H=('ne_cloth_plum', 4.8), D=('ne_cloth_plum', 2.4), f=('ne_paint_cream', 6.6), F=('ne_paint_cream', 5.0), r=('ne_hair', 7),
           c=('ne_cloth_green', 2.4), C=('ne_cloth_green', 5.4), a=('ne_cloth_green', 4.4))
RHEAD = {'road': ['...hhHH...',
                  '..hhhhHH..',
                  '.DhhhhhHH.',
                  '.DhhhhhHH.',
                  '.FffffffF.',
                  '.ffffffff.',
                  'DFrssssrFH',
                  'DFsessesFH',
                  'DFsssnssFH',
                  '.FssssssF.',
                  '.DssmmssH.',
                  '...ssss...'],
         'down': ['...hhHH...',
                  '..hhhhHH..',
                  '.DhhhhhHH.',
                  '.DhhhhhHH.',
                  '.FffffffF.',
                  '.ffffffff.',
                  'DFssssrrFH',
                  'DFlsslssFH',
                  'DFsnssssFH',
                  '.FssssssF.',
                  '.DsmmmssH.',
                  '...ssss...']}
RHEAD['blink'] = [row.replace('e', 'l') for row in RHEAD['road']]
EYES = {0: 'road', 4: 'blink', 5: 'road', 13: 'down', 15: 'road', 25: 'blink', 26: 'road'}


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, r=1.45):
    """An arm of two equal bones from shoulder a to hand c, lighter than the body, with a dark edge; raises ValueError when the hand is out of reach."""
    b = elbow(a, c, bone, side)
    on = along(a, b, r) | along(b, c, r)
    T.put(shifted(on, 0, 1) | shifted(on, -1, 0) | shifted(on, 1, 0), MAN['c'][0], 1.0)
    T.put(on, *MAN['a'])
    T.put(on & ~shifted(on, 0, 1), *MAN['C'])


def rancher(T, up, p):
    b = up + (28 <= p < 30)                                                   # the bump lifts her, not the wheel, and she is the last to settle
    y, cx = YY + b, 50
    g = warm(up, p)
    on = (np.abs(XX + .5 - cx) < np.minimum(7, 3 + 1.7 * (y - 42))) & (y >= 42) & (y <= 57)
    T.put(on, *MAN['c'])
    T.put(on & (np.abs(XX + .5 - cx) < 3) & (y == 42), *MAN['a'])
    for s in (-1, 1):                                                         # below the dash: shins and boots
        T.put((np.abs(XX + .5 - cx - s * 4.4) < 2.6) & (YY + up > 57) & (YY + up <= 67), 'ne_denim', whole(2.6 + 1.6 * g, 2))
        toe = (np.abs(XX + .5 - cx - s * 4.8) < 3.4 - (YY + up == 68)) & (YY + up > 67) & (YY + up <= 71)
        T.put(toe, 'ne_elmbark', whole(1.6 + 2.4 * g, 2))
        T.put(toe & (YY + up == 68), 'ne_elmbark', whole(3.2 + 2.4 * g, 2))
    dash(T, up, p)
    look = at_pose(EYES, p)
    T.sprite(RHEAD[look], cx - 5 - (look == 'down'), 43 - b, MAN)
    y = YY + up
    for s in (-1, 1):
        arm(T, 'rancher', (cx + s * 5.8, 45.5 - b), (cx + s * 4.4, 50.0 - up), 5.5, -s)
    d = ((XX + .5 - cx) / 7.4) ** 2 + ((y + .5 - 54.5) / 5.4) ** 2
    rim = (d < 1.14) & (d > .72)
    T.put(d <= .72, 'ne_cabwarm', 1.0)                                        # through the wheel: her lap in the shade, the hub and three spokes
    T.put((d <= .72) & (y <= 52), MAN['c'][0], 2.0)
    T.put((np.abs(XX + .5 - cx) < 7) & (y == 53), 'ne_elmbark', 4.0)
    T.put((np.abs(XX + .5 - cx) < 1.1) & (y > 54) & (y < 60), 'ne_elmbark', 3.0)
    T.put((np.abs(XX + .5 - cx) < 2.1) & (y >= 52) & (y <= 54), 'ne_elmbark', 3.0)
    T.put(rim, 'ne_elmbark', whole(np.interp(y, (49, 60), (6.4, 4.4)), 2))
    for s in (-1, 1):
        x = cx + s * 4.6
        T.put(box(x - 1.6, 48 - up, x + 1, 50 - up), *MAN['S'])
        T.put(box(x - 1.6, 50 - up, x + 1, 50 - up), *MAN['m'])
        T.dot(cx - .5 + s * 2.5, 49 - up, *MAN['S'])                          # the thumb along the rim


def scene(p, art):
    p %= BEATS
    up = LIFT[art]
    out, T = Tones(), Tones()
    squall(out, up, p)
    cab(T, art)
    dog(T, up, p)
    rancher(T, up, p)
    heater(T, up, p)
    calf(T, up, p)
    im = np.zeros((N, N, 3))
    out.lay(im)
    T.lay(im)
    return im


def film(art):
    poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
    return np.stack([poses[beat(k)] for k in range(FRAMES)])


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the passenger')


if __name__ == '__main__':
    roof = {'cab roof': [(y, pk.shade('ne_cabwarm', 2.4)) for y in (0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=roof)
    pk.finish(problems, code)
