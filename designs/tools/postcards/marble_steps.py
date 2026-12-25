"""marble-steps: a row of Baltimore brick houses, each with its white marble steps, and the neighbours out scrubbing them on a sunny Saturday morning; one of the Maryland series, for 2 May 2028, on a 64x64 LED panel.

The picture. A warm brick front seen straight on, with three doors in three colours under plain tin hoods, a sash window between each two, a low foot of grey stone, and before every door three marble steps. Four neighbours are at work: a tall bald man on one knee, one hand on the handle of the pail; a woman of seventy with white curls in a lilac housecoat; a girl of eight with a red-brown plait, both hands on the brush; a young man with a short black beard, bent, one hand on the step. A shaggy brown dog sits by the pail in the middle, its front paws in the puddle.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). All four scrub in one rhythm. The woman does the last strip of the lowest step, gets up, steps back, puts a hand to the small of her back lets the brush hang by her side and admires the only perfectly white steps in the row. The dog stands up out of the puddle and walks up them, one brown print after another, and lies down at the top in the sun with its eyes shut and its tail going. She looks; nobody scolds. Then she kneels down again and starts at the bottom step, and the girl takes the print at her end. The dog, politely, gets up so that they can reach, comes down and sits where it sat. She follows the prints up, step by step, and takes the last one on her way down.

How the loop closes. The brush is seen on every print before that print is gone, the two on the pavement dry in the sun, the dog walks back to its own place on its own legs, and its paws are in the puddle again. The woman comes down backwards, so the lowest step, where she has been kneeling, is the last she has to do, and that is where the loop begins.

The face. The light text pair stands on brick in the shade of the cornice at the top edge; the edge of that shade lies on row 28, and below it the front is in the sun. On the face the heads of door and window start under the date, and nothing changes at x 10-54 above row 28. The art version stands six rows higher, all in the sun, with the window boxes of the floor above, the kerb and the edge of the road.

Facts, each from a page that was read. Baltimore Heritage, Anatomy of a Rowhouse: most of the marble came from quarries in Baltimore County near Texas and Cockeysville, the Beaver Dam quarry having given an estimated 60 percent of the city's marble steps; pressed brick on the fronts from the 1850s. Maryland Geological Survey, Building Stones of Maryland: Cockeysville marble was popular for the front steps of row houses by the 1840s and 1850s. National Register nominations: the Old West Baltimore district lists entrances with three marble steps and one with four; the Hollins-Roundhouse district gives fronts of 13 to 14 feet on the main streets, 12 on the side streets and 11 to 11.5 on the alley streets; the East Monument district describes two-storey, two-bay red brick houses with cornices and marble steps. Baltimore Magazine: scrubbing was done on Saturday mornings, children too, with a metal bucket of warm water, a wooden scrub brush, a rag and scouring powder, kneeling on the step below the one that is being cleaned; other households swore by pumice. City of Boise, handout on the residential code: a riser is at most 7 3/4 inches.

Sizes, at 10 px to the metre. The woman stands 16 px high (1.6 m); the others kneel or bend, 13 to 16 px. Door to door 31 px, 3.1 m: a little under the narrowest front in the sources, 11 feet, 3.35 m. A step 2 rows of riser (0.2 m) and 2 rows of tread seen from above; 12 px across at the top, 1.2 m, and 2 px more for each step nearer to us. A door 8 px wide. Pail 5 px across, 0.4 to 0.5 m: life would be 3. Brush 3 px long, 0.3 m: life would be 2. The dog 6 rows to the back and 10 px long with its muzzle: a medium dog a fifth larger than life, or its face would be lost. Prints 2 px, larger than any paw, or nobody would see them.

Where it departs from them. The upper windows are left out on the face and shown only by their flower boxes in the art. No basement windows, railings or house numbers, and no painted window screens.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'marble-steps'
FRAMES, SPEED = 48, 200
META = {"title": "The White Steps", "category": "creative",
        "description": "Saturday morning on a row of brick houses in Baltimore, Maryland: every door has its white marble steps, and the neighbours are out with brushes and buckets to scrub them. One of them finishes, gets up, puts a hand to the small of the back and admires the shine. Then a shaggy brown dog who has been sitting in the puddle walks up the clean steps, print after print, and lies down at the top in the sun, very content. "
                       "#maryland #baltimore #rowhouse #dog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- new in this series
    'md_stillbay': pk.make_ramp(['#1C3E50', '#3C6C7C', '#7AA6AE', '#B3CFCC', '#DCE8DA', '#FFF9E2']),
    'md_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_marbleshade': pk.make_ramp(['#4A4A58', '#7E7C82', '#ACA8A2', '#D6CFC2', '#F4ECD8', '#FFFFF2']),
    'md_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'md_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'md_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'md_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'md_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'md_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'md_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'md_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'md_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'md_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'md_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('md_stillbay', 'md_slate',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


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


# ---- the plan, in the rows of the face version, 10 pixels to the metre; the art version stands UP rows higher
UP = {False: 0, True: 6}
DOORS = (0, 31, 62)                                                          # the middle column of each door
FLOOR = 42                                                                   # the row of the top step's tread
MARBLE = 'md_fencewhite'


# ---- what happens, by pose
HERS = {0: 'far', 1: 'near', 2: 'mid', 3: 'far', 4: 'near', 5: 'mid', 6: 'far', 7: 'kneel', 8: 'rise', 9: 'stand', 18: 'look', 22: 'rise', 23: 'kneel', 24: 'far', 25: 'mid', 26: 'near', 27: 'kneel', 28: 'middle far', 29: 'top far', 30: 'top close', 31: 'middle near'}
DOG = {0: 'sit', 10: 'stand', 11: 'climb 1', 12: 'climb 2', 13: 'climb 3', 14: 'top', 16: 'lie', 25: 'top', 26: 'down 1', 27: 'down 2', 28: 'walk', 29: 'sit'}
#       the prints: column and row on the steps, the pose at which a paw leaves one, the pose at which the brush (on the pavement the sun) has taken it away
PRINTS = ((35, 58, 11, 21), (32, 56, 11, 22), (34, 51, 12, 25), (28, 50, 12, 25), (33, 46, 13, 29), (31, 47, 13, 32), (34, 43, 14, 30), (32, 42, 14, 31))


def stairs(T, c, u, s, shine):
    """Three marble steps before a door: a light tread, a riser a step darker; each a column wider at both ends than the one above, because it is nearer."""
    for k in range(3):
        x0, x1, y = c - 6 - k, c + 5 + k, FLOOR + 4 * k - u
        T.put(box(x0, y, x1, y + 1), MARBLE, 8.6 + s)
        T.put(box(x0, y + 2, x1, y + 3), 'md_marbleshade', 6.0 + s)
        T.put(box(x1, y + 2, x1, y + 3), 'md_wadsilver', 5.0 + s)
        T.put(box(x0, y + 1, x1, y + 1), MARBLE, 10 if k in shine else 7.4 + s)
        for i, j in ((2 + 3 * k, 2), (3 + 3 * k, 3), (9 - 2 * k, 3)):        # a thin grey vein
            T.dot(x0 + i, y + j, 'md_marbleshade', 5.2 + s)


def front(T, art, u):
    """The brick front: courses in two close reds, the upper part in the shade of the cornice on the face."""
    y = YY + u
    course = np.floor(y / 2.0)
    brick = np.floor((XX + 3 * (course % 2)) / 6.0)
    tint = .5 * (_hash(brick, course, 7) > .62)
    if art:
        T.put(y < 48, 'md_rowbrick', 3.6 + tint)
    else:
        T.put(y < 28, 'md_rowbrick', whole(np.interp(y, (4, 14, 27), (.5, .7, 1.1)), 2) + .8 * tint)
        T.put((y >= 28) & (y < 48), 'md_rowbrick', 3.6 + tint)
        T.put(y < 3, 'md_paint_green', 2.4)
        T.put(y == 2, 'md_paint_green', 3.4)
        T.put(y == 3, 'md_rowbrick', 0)
    if art:                                                                  # the window boxes of the floor above
        for x in (15, 46):
            T.put(box(x - 4, 9 - u, x + 4, 10 - u), 'md_darkwood', 4.0)
            T.put(box(x - 4, 11 - u, x + 4, 11 - u), 'md_rowbrick', 2.6)
            T.put(box(x - 4, 6 - u, x + 4, 8 - u), 'md_cloth_green', 3.4)
            for i, j in ((-4, 7), (-2, 6), (0, 8), (1, 6), (3, 7), (4, 8)):
                T.put(box(x + i, j - u, x + i + (i < 4), j - u), 'md_coral', 6.0)
    # the low grey stone foot of the houses
    T.put((y >= 41) & (y < 48), 'md_greystone', 3.2 + .4 * (_hash(np.floor(XX / 7.0), np.floor((y - 41) / 4), 3) > .5))
    T.put(y == 40, 'md_greystone', 6.4)
    T.put(y == 47, 'md_greystone', 2.0)
    for x in (15, 46):
        window(T, x, u, 21 if art else 24)
    for c, k in zip(DOORS, (0, 1, 2)):
        door(T, c, u, k, 21 if art else 25)


PAINT = (('md_cloth_green', 3.4), ('md_shirtblue', 3.6), ('md_mustard', 5.0))


def window(T, x, u, top):
    """A sash window about column x, its frame from row `top` down, one bar across."""
    T.put(box(x - 3, top - u, x + 3, 37 - u), 'md_wadsilver', 6.0)
    T.put(box(x - 2, top + 1 - u, x + 2, 36 - u), 'md_slate', 2.4)
    T.put(box(x - 2, top // 2 + 19 - u, x + 2, top // 2 + 19 - u), 'md_wadsilver', 4.6)
    T.put(box(x - 4, 38 - u, x + 4, 38 - u), MARBLE, 7.0)
    T.lift(box(x - 3, 39 - u, x + 5, 39 - u), -1.0)


def door(T, c, u, k, top):
    """A door in its frame, number k of the row; on the face its head lies behind the hood, clear of the date."""
    name, s = PAINT[k]
    T.put(box(c - 6, top - u, c + 5, 41 - u), 'md_wadsilver', 4.4)
    T.put(box(c - 6, top - u, c - 6, 41 - u) | box(c - 6, top - u, c + 5, top - u), 'md_wadsilver', 5.4)
    T.put(box(c - 4, top + 2 - u, c + 3, 41 - u), name, s)
    T.put(box(c - 4, top + 2 - u, c - 4, 41 - u), name, s - 1.0)
    T.put(box(c - 2, 32 - u, c + 1, 35 - u), name, s - .6)
    T.dot(c + 2, 37 - u, 'md_brass', 7)
    for j in range(5):                                                       # a plain tin hood over the door
        T.put(box(c - 6 - (j > 1) - (j > 3), 26 + j - u, c + 5 + (j > 1) + (j > 3), 26 + j - u), 'md_seaglaze', 5.4 - .5 * j)
    T.lift(box(c - 6, 31 - u, c + 8, 32 - u), -1.0)


def ground(T, art, u):
    """The pavement; in the art version the kerb and the edge of the road as well."""
    y = YY + u
    T.put(y >= 48, 'md_greystone', 6.0 + .3 * (_hash(np.floor(XX / 9.0), np.floor((y - 48) / 5), 5) > .5))
    T.put(y == 48, 'md_greystone', 4.6)
    if art:
        T.put(y >= 64, 'md_greystone', 7.6)
        T.put(y >= 65, 'md_greystone', 5.0)
        T.put(y >= 66, 'md_cobble', 4.0)


def shade(T, x0, x1, y, u):
    """The short shadow of what stands on the pavement; the sun is high at the left."""
    T.lift(box(x0, y - u, x1, y - u), -1.4)


# ---- the people. All are drawn on sheets of their own looking left, the nose on column 20 and the shoes on row 40
def someone(**k):
    s, v = k['s']
    k.update(m=(s, v - .6), n=(s, v + .3), e=('md_hair', 0), S=(s, v - 1.2), F=(k['f'][0], k['f'][1] - 1.4))
    return k


WHO = {'old': someone(s=('md_skincoffee', 4.7), h=('md_hair', 9.4), H=('md_hair', 9.0), c=('md_violetshade', 7.0), C=('md_violetshade', 6.0), a=('md_violetshade', 8.2), j=('md_violetshade', 6.4), J=('md_violetshade', 5.2), f=('md_denim', 2.4)),
       'bald': someone(s=('md_skinchestnut', 5.0), h=('md_hair', 8.2), H=('md_skinchestnut', 6.0), E=('md_skinchestnut', 3.8), c=('md_cloth_white', 7.4), C=('md_cloth_white', 6.0), a=('md_cloth_white', 8.4), j=('md_denim', 3.0), J=('md_denim', 2.0), f=('md_darkwood', 2.6)),
       'girl': someone(s=('md_skinlight', 5.6), h=('md_ginger', 3.0), H=('md_ginger', 4.2), b=('md_cloth_teal', 5.0), c=('md_cloth_yellow', 6.0), C=('md_cloth_yellow', 4.8), a=('md_cloth_yellow', 7.0), j=('md_denim', 4.4), J=('md_denim', 3.4), f=('md_cloth_white', 8.0)),
       'young': someone(s=('md_skinolive', 5.0), h=('md_hair', .8), H=('md_hair', 2.0), c=('md_cloth_teal', 5.0), C=('md_cloth_teal', 3.8), a=('md_cloth_teal', 6.0), j=('md_denim', 2.0), J=('md_denim', 1.2), f=('md_darkwood', 2.6))}
HEAD = {'old': ['..hhhh.', '.hhhhHH', '.sshhHH', '.sesshH', 'nssssHH', '.smmss.', '..sss..'],
        'bald': ['..ssss.', '.sHssss', '.sesssh', 'ssssEsh', '.sssshh', '.smsss.', '..sss..', '...ss..'],
        'girl': ['..hhhh.', '.hhHhhh', '.sshhhh', '.sesshh', 'nssss.h', '.smms.h', '..sss.h', '......b'],
        'girl up': ['..hhhh.', '.shHhhh', '.sesshh', 'nssshhh', '.sssshh', '.smms.h', '..sss.h', '......b'],
        'young': ['..hhhh.', '.hhHhhh', '.sshhhh', '.sesshh', 'nssshhs', '.hmmhs.', '..hhh..']}
BONE = {'old': 2.7, 'bald': 2.9, 'girl': 2.3, 'young': 2.8}
#        the body below the neck: rows down to the shoes, the first column, and the shoulder (from the nose's column, rows above the shoes)
KNEEL = ['.cccc...', 'ccccC...', 'ccccC...', '.cccC...', 'jjjjjj..', 'jjjjjjff']
BODY = {'kneel': (KNEEL, 0, (2.8, 4.6)),
        'stand': (['.cccc', 'ccccC', 'ccccC', 'ccccC', 'jjjjJ', 'jjjjJ', 'jjjjJ', '.ss.S', '.ff.F'], 1, (3.2, 7.6)),
        'rise': (['.cccc...', 'ccccC...', 'ccccC...', '.jjjJ...', 'jjjjJJ..', 'jj.jjJf.', 'ff..jjff'], 0, (2.8, 5.6)),
        'half': (['.cccc...', 'ccccC...', 'ccccC...', '.cccC...', 'jjjjjj..', 'jj..jjj.', 'ff..jjff'], 0, (2.8, 5.6)),
        'bent': (['....ccc...', '...ccccc..', '....ccccc.', '.....ccccC', '......jjjj', '......jjjJ', '......jj.J', '......jj.J', '......jj.J', '......ff.F'], 0, (4.6, 9.0))}


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []


#        a scrubbing brush: a block of brown wood under the hand, grey bristles under that
TOOL = {'w': ('md_honeywood', 4.0), 'b': ('md_steel', 6.4)}
BRUSH = {'down': ((-2, 1, 'w'), (-1, 1, 'w'), (0, 1, 'w'), (-2, 2, 'b'), (-1, 2, 'b'), (0, 2, 'b')),
         'held': ((-3, 1, 'w'), (-2, 1, 'w'), (-1, 1, 'w'), (-3, 2, 'b'), (-2, 2, 'b'), (-1, 2, 'b'))}


def person(T, who, pose, x, y, near, far, turn=False, look=''):
    """One neighbour with the nose on column x and the shoes on row y. near and far: the wrist from the shoulder, the side of the elbow, and whether it holds the brush."""
    C, S = WHO[who], Tones()
    rows, x0, (ax, ay) = BODY[pose or 'half']
    top = 40 - len(rows) + 1
    a = (20 + ax, 40 - ay)

    def arm(w, back):
        dx, dy, side, holds = w
        b = (a[0] + (1.8 if holds == 'back' else 0), a[1])
        wrist = b[0] + dx, b[1] + dy
        e = joint(b, wrist, side, BONE[who])
        ARMS.append((who, pose, 'far' if back else 'near', b, e, wrist))
        skin = C['s'][0], C['s'][1] - .5 * back
        S.put(along(e, wrist, .6), *(C['C' if back else 'a'] if who == 'old' else skin))
        S.put(along(b, e, .7), *C['C' if back else 'a'])
        hx, hy = int(np.floor(wrist[0] + .5)), int(np.floor(wrist[1] + .5))
        for i, j, c in BRUSH.get(holds, ()):
            S.dot(hx + i, hy + j, *TOOL[c])
        if holds != 'back':
            S.dot(hx, hy, *skin)
            S.dot(hx - 1, hy, *skin)

    if far:
        arm(far, True)
    if pose:                                                                 # None: the near arm alone, over something that stands before the figure
        S.sprite(rows, 20 + x0, 40, C)
        S.sprite(HEAD[who + ' up' if look == 'up' else who], 20 - (look == 'on'), top - 1, C)
    if near:
        arm(near, False)
    for v, h in zip(*np.nonzero(S.step >= 0)):
        T.dot(x + (20 - h if turn else h - 20), y + v - 40, S.names[S.name[v, h]], S.step[v, h])


def pail(T, x, y, u):
    """A zinc pail of water with its handle up."""
    shade(T, x + 1, x + 6, y + 1, u)
    T.sprite(['.hhh.', 'h...h', 'LWWWk', 'bLbbk', 'bLbbk', '.bbk.'], x, y - u, {'b': ('md_steel', 5.6), 'k': ('md_steel', 4.0), 'L': ('md_steel', 7.6), 'h': ('md_steel', 2.0), 'W': ('md_stillbay', 8.0)})


FUR = {'d': ('md_dog', 3.6), 'D': ('md_dog', 2.2), 'l': ('md_dog', 5.4), 'L': ('md_dog', 6.8), 'e': ('md_hair', 0), 'n': ('md_hair', .4), 't': ('md_dog', 4.4)}
#        the dog, looking left: rows and the column of its first one from the pose's own column
SHAG = {'sit': ['..ddd...', '.dddDd..', '.eddDD..', 'nLldDD..', '.lldddd.', '..lddtdd', '..lddtdd', '..ld.ddt', '..LL.ddt'],
        'stand': ['..ddd....t', '.dddDd..tt', '.eddDDdddt', 'nLldDddddd', '.lldddtdd.', '...lddtdl.', '...dd.ddd.', '...LL..LL.'],
        'climb': ['..ddd......', '.dddDd.....', '.eddDDd..tt', 'nLldDdddtt.', '.lldddtd...', '..Llddddd..', '...LL.dtddd', '.......dddt', '.......d.dd', '.......LLLL'],
        'down': ['.........t', '........tt', '.....ddddt', '..dddddtd.', '.dddDdddd.', '.eddDdtdd.', 'nLldDd.dd.', '.llddd.LL.', '..ldd.....', '..dd......', '..LL......'],
        'lie': ['..ddd.....', '.dddDd....', '.DddDdddd.', 'nLldDdtddd', '.lLLdLLddt'],
        'wag': ['..ddd.....', '.dddDd...t', '.DddDddddt', 'nLldDdtdd.', '.lLLdLLdd.']}


def dog(T, p, u):
    """The dog, whole in every pose; its last row stands on the pavement or on a tread."""
    state = at_pose(DOG, p)
    x, y, rows = {'sit': (31, 62, 'sit'), 'stand': (29, 61, 'stand'), 'climb 1': (28, 56, 'climb'), 'climb 2': (26, 52, 'climb'), 'climb 3': (26, 48, 'climb'), 'top': (27, 43, 'stand'), 'lie': (28, 43, 'lie'), 'down 1': (28, 51, 'down'), 'down 2': (28, 56, 'down'), 'walk': (29, 60, 'stand')}[state]
    if y > 53:
        shade(T, x + 2, x + 9, y + 1, u)
    if state == 'lie' and p in (17, 19, 21, 23):
        rows = 'wag'
    T.sprite(SHAG[rows], x, y - u, FUR)


def scene(p, art):
    u = UP[art]
    T = Tones()
    front(T, art, u)
    ground(T, art, u)
    clean = tuple(k for k, (on, off) in enumerate(((14, 31), (13, 32), (12, 28))) if not on <= p < off and (k < 2 or p > 6))
    for i, c in enumerate(DOORS):
        stairs(T, c, u, 0 if i == 1 else -1.0, clean if i == 1 else ())
    for x, y, on, off in PRINTS:
        if on <= p < off:
            T.put(box(x, y - u, x + 1, y - u), 'md_dog', 3.4)
    # the puddle
    T.put(((XX - 31) / 7.0) ** 2 + ((YY - 61 + u) / 2.4) ** 2 < 1, 'md_stillbay', 4.6)
    T.put(box(29, 60 - u, 33, 60 - u) | box(31, 62 - u, 35, 62 - u), 'md_stillbay', 7.4)
    r = (0, 1, 2, 1)[p % 4]
    h = at_pose(HERS, p)
    low = {'stand': (17, 25, 58), 'look': (17, 25, 58), 'rise': (17, 26, 56), 'kneel': (17, 26, 54), 'far': (17, 26, 54), 'mid': (17, 26, 54), 'near': (17, 26, 54)}
    for x0, x1, y in ((8, 16, 55), (48, 55, 57), (41, 47, 54), low.get(h, (0, -1, 0))):
        shade(T, x0, x1, y, u)
    # at the left door the tall one, on one knee, a hand on the handle of the pail
    person(T, 'bald', 'half', 8, 54 - u, None, (-5.6 + r, .6, -1, 'down'))
    pail(T, 4, 57, u)
    person(T, 'bald', None, 8, 54 - u, (-4.4, 3.4, -1, ''), None)
    # at the right door the young one, bent, a hand on the step
    person(T, 'young', 'bent', 58, 56 - u, (-1.8, 3.6, -1, ''), (-5.0 + r, 2.0, -1, 'down'), turn=True)
    # at the right side of the middle steps the girl, both hands on the brush; it lies still on the step while she watches the dog
    if 8 < p < 23 or 25 < p < 28:
        person(T, 'girl', 'kneel', 39, 53 - u, (-2.4, .6, -1, ''), (-3.5, .6, -1, 'down'), look='up' if 12 < p < 23 else '')
    else:
        person(T, 'girl', 'kneel', 39, 53 - u, (-3.0 + r / 2, .6, -1, ''), (-4.5 + r / 2, .6, -1, 'held'))
    lean = {'far': -5.0, 'mid': -4.2, 'near': -3.4, 'close': -2.4}
    if h in ('stand', 'look'):
        person(T, 'old', 'stand', 23, 57 - u, (.2, 3.2, -1, 'back'), (-3.2, 3.4, -1, 'held'), turn=True, look='on' if h == 'look' else '')
    elif h == 'rise':
        person(T, 'old', 'rise', 24, 55 - u, (-2.0, 2.4, -1, ''), (-3.8, 2.0, -1, 'held'), turn=True)
    elif h == 'kneel':
        person(T, 'old', 'kneel', 25, 53 - u, (-1.8, 2.0, -1, ''), (-2.6, .6, -1, 'down'), turn=True)
    elif h in lean:
        person(T, 'old', 'kneel', 25, 53 - u, (-1.8, 2.0, -1, ''), (lean[h], .6, -1, 'down'), turn=True)
    else:                                                                    # she follows the prints up the steps
        k, h = h.split()
        person(T, 'old', 'kneel', *((30, 49 - u) if k == 'middle' else (31, 45 - u)), (-1.6, 2.0, -1, ''), (lean[h], .6, -1, 'down'), turn=True)
    pail(T, 24, 62, u)
    dog(T, p, u)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the white steps')


if __name__ == '__main__':
    skies = {'the brick front in the shade of the cornice': [(y, pk.shade('md_rowbrick', s)) for y, s in ((4, .6), (14, .8), (26, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
