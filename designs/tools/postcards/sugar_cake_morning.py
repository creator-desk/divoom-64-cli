"""sugar-cake-morning: a baker presses dimples into a pan of potato dough and fills them with butter and brown sugar, and the smell brings a neighbour's nose to the window; Sugar Cake, for the North Carolina series, 3 April 2029, on a 64x64 LED panel.

The picture. A bakery in Winston-Salem before sunrise, dusk-violet wall, one enamel lamp. A baker in a white kerchief, pale blue shirt and indigo bib apron, tied at the back, stands behind a long table and works on a wide shallow pan. At the left a steel deck oven, cut by the picture's edge, with a pan behind its glass: brown crust and gold puddles that swell and sink. At the right a tall window, still blue, and outside it an old man with a white moustache, a brown cap and a mustard scarf.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She works along the pan. One hand presses, three fingers at a time; the other follows two steps behind with butter and brown sugar, so that one pan shows it all: smooth dough, dimples, sugar. In the oven the puddles rise. Outside, the old man comes a step nearer, and another, and stoops until his nose is flat on the glass and his breath spreads on it. Then he remembers himself and stands up straight, and the breath stays behind on the pane, with one small clear spot where his nose was. She looks up, sees it, laughs with her eyes shut, and holds up one hand: five more minutes.

How the loop closes. Pans stand along the whole table, one after another. When hers is full she turns, slides it on toward the oven with one hand and draws the next pan of smooth dough along with the other. The row is the same as before, one pan further. The butter in the full pan has gone soft and dull by then, as in the one before it. The mist shrinks and is gone; the old man, who has not left, leans in again, because the smell has not left either. The pan in the oven is the same one throughout: it does need its five minutes.

The face. Clock and date stand on the calm wall in the light text pair. The lamp hangs beside them on the left, the window begins four columns past the last digit, and she, the pans and everything that moves near the middle lie from row 28 down. The art version stands nine rows higher, with the lamp above her, and shows the shelf under the table: potatoes in a box and a stack of clean pans.

Facts, each from a page that was read. Wikipedia on the cake: a sweet yeast dough with mashed potato, left to rise in a flat pan; before baking deep wells are pressed into it with the finger tips; butter, brown sugar and cinnamon make a crust on top; it is a breakfast cake in North Carolina, sold fresh in Winston-Salem. The city's visitor site: a sheet pan of 12 by 18 inches, small dents with the fingers, not through to the pan, 15 to 17 minutes at 365 degrees Fahrenheit. The Idaho potato commission's recipe: fingertip holes an inch to an inch and a half apart, brown sugar and cinnamon sprinkled on, then butter; pans up to 13 by 18 inches. Wikipedia on sheet pans: a full one is 18 by 26 inches with a rim of one inch.

Sizes. The baker's head is 10 px from chin to kerchief, about 42 px to the metre. A full sheet pan of 0.66 m comes to 28 px; it is drawn 26 wide, and its depth of 0.46 m, seen from slightly above, 11 rows. She shows 22 px above the table. Both her arms are 12.6 px from shoulder to wrist in every pose, two bones of 6.3.

Where it departs from them. A finger's dent of 2 cm would be less than one pixel; it is drawn 2 by 2, one of shade and one of light, and there are 15 to a pan, not a hundred or more. The recipes that were read melt the butter first or pour it last; the pats that are laid in here are a bakery's shorter way and our own choice. Breath on a cold pane is gone in a few seconds; here it waits until she has seen it. The bakery, its people and their clothes are our own and copy no real ones, and nothing carries any writing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sugar-cake-morning'
FRAMES, SPEED = 48, 200
META = {"title": "Sugar Cake", "category": "creative",
        "description": "Before sunrise in a Winston-Salem bakery, one warm lamp. A baker presses dimples into a wide pan of soft potato dough; her other hand follows with butter and brown sugar. In the oven the puddles rise and turn gold. The smell gets out before the cake does: a nose comes to the window, pink and flat against the glass, and leaves its spot in the breath on the pane. Five more minutes. "
                       "#northcarolina #sugarcake #bakery #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_boatplank': pk.make_ramp(['#4E2A24', '#8E5632', '#C88C4E', '#E8BC7C', '#F8E0B0', '#FFF8E2']),
    'nc_bakerydawn': pk.make_ramp(['#121832', '#2A2C4E', '#54485E', '#967058', '#DCA868', '#FFEABA']),
    'nc_potatodough': pk.make_ramp(['#8A6448', '#BC9262', '#E4C28C', '#F6DEB2', '#FEF2D8', '#FFFEF8']),
    'nc_brownsugar': pk.make_ramp(['#42201A', '#80421C', '#C07A24', '#EEB040', '#FFDC84', '#FFF8D4']),
    'nc_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'nc_skinwalnut': pk.make_ramp(['#1C1018', '#42241F', '#70432C', '#A06C46', '#D0A074', '#F6DAB6']),
    'nc_ovenglow': pk.make_ramp(['#241018', '#5A2418', '#A44C1C', '#E08C34', '#FCC868', '#FFF2C4']),
    'nc_shirt': pk.make_ramp(['#26345C', '#4A648E', '#7E9EBC', '#AEC8D4', '#D8E4E0', '#FBF8EC']),
    'nc_apron': pk.make_ramp(['#12142E', '#20284E', '#34407A', '#5A689C', '#94A0BE', '#DCE0E2']),
    'nc_kerchief': pk.make_ramp(['#4A4466', '#847C92', '#BEB2B0', '#E6DCCC', '#FAF4E4', '#FFFEF6']),
    'nc_butterpat': pk.make_ramp(['#7A5022', '#C0923A', '#ECC868', '#FAE6A0', '#FFF6CE', '#FFFEF0']),
    'nc_sugarfilm': pk.make_ramp(['#4A2A22', '#7E4C30', '#AE7848', '#D2A470', '#ECD0A4', '#FBF0DC']),
    'nc_potato': pk.make_ramp(['#2E2020', '#64463A', '#9C7650', '#C8A272', '#E8CC9E', '#FBF0D6']),
    'nc_nosepink': pk.make_ramp(['#5C2C38', '#A2605E', '#DE9288', '#F6B8AA', '#FFD8CC', '#FFF4EE']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'nc_teakshade': pk.make_ramp(['#1C121E', '#40262A', '#6E4236', '#A26C4A', '#D8A876', '#FAE2B6']),
    'nc_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'nc_ovenwall': pk.make_ramp(['#34202C', '#6C463A', '#A67A50', '#DAB070', '#F6DAA2', '#FFF6DE']),
    'nc_glaze': pk.make_ramp(['#2E4274', '#5A7CAE', '#8EB4D4', '#BEDAE8', '#E6F4F6', '#FFFFFF']),
    'nc_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'nc_beforedawn': pk.make_ramp(['#0C1430', '#1A2A5A', '#2E4C86', '#5478AC', '#8EAACA', '#D2DAE0']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nc_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
})
# drawn in quarter steps
FINE = ('nc_bakerydawn', 'nc_lampamber', 'nc_beforedawn', 'nc_slate',)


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


# ---- the plan, in the rows of the face; the art version stands UP rows higher
UP = {True: 9, False: 0}
LIFT = [0]
TABLE = 48                                                                    # the first row of the table's top
FRONT = 64                                                                    # its front edge: only the art version shows it


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included, in the rows of the face."""
    r = YY + LIFT[0]
    return (XX >= x0) & (XX <= x1) & (r >= y0) & (r <= y1)


def at_pose(table, t):
    """What a table of (first pose: state) says at pose t."""
    return table[max(q for q in table if q <= t)]


# ---- the room
LAMP = {True: (24, 22), False: (8, 21)}                                       # the lamp's middle and the last row of its shade


def wall(T, art):
    r = YY + LIFT[0]
    s = np.interp(YY, (0, 12, 25, 31, 37), (.6, 1.4, 2.4, 2.9, 3.3))
    lx, ly = LAMP[art]
    d = np.hypot((XX - lx) / 1.3, r - ly - 8)
    glow = np.interp(d, (4, 10, 17, 26), (1.4, 1.1, .5, 0))
    top = 9.0 if art else np.interp(r, (0, 24, 27, 34), (3.1, 3.1, 3.4, 4.6))       # the figures of the clock keep a calm wall
    T.put(XX >= 0, 'nc_bakerydawn', whole(np.minimum(np.minimum(s + glow, 4.6), top), 4))


def lamp(T, art):
    """A plain enamel shade on a cord, and the bulb under it."""
    x, y = LAMP[art]
    for k in range(-9, y - 4):
        T.dot(x, k, 'nc_railshine', 1.4)
    T.sprite(['....ss....', '...sSss...', '..sSSsss..', '.sSSssssd.', 'sSSsssssdd', '...bBBb...'], x - 5, y + 1, dict(s=('nc_railshine', 4.4), S=('nc_railshine', 6.0), d=('nc_railshine', 3.2), b=('nc_lampamber', 7.6), B=('nc_lampamber', 9.6)))


# ---- the window and the neighbour outside
PANE = (50, 17, 63, 45)


def window(T):
    x0, y0, x1, y1 = PANE
    r = YY + LIFT[0]
    T.put(box(x0 - 2, y0 - 2, 63, y1 + 1), 'nc_raftwood', 6.0)
    T.put(box(x0 - 2, y0 - 2, x0 - 2, y1 + 1), 'nc_raftwood', 7.0)
    T.put(box(x0 - 1, y0 - 1, x1, y0 - 1), 'nc_raftwood', 4.2)
    T.put(box(x0 - 1, y0 - 1, x0 - 1, y1), 'nc_raftwood', 4.2)
    T.put(box(x0, y0, x1, y1), 'nc_beforedawn', whole(np.interp(r, (y0, 38), (2.4, 5.6)), 4))
    roof = np.array([39, 39, 38, 37, 36, 35, 36, 37, 38, 39, 39, 39, 38, 38])[np.clip(XX - x0, 0, 13).astype(int)]
    T.put(box(x0, y0, x1, y1) & (r >= roof), 'nc_beforedawn', 2.0)


def sill(T):
    x0, y0, x1, y1 = PANE
    T.put(box(x0 - 3, y1 + 1, 63, y1 + 1), 'nc_raftwood', 7.4)
    T.put(box(x0 - 2, y1 + 2, 63, y1 + 2), 'nc_raftwood', 3.0)


NEAR = ['..ccccc...',
        '.cCCCcccc.',
        'cCCccccccc',
        '.dddddddd.',
        '.hssssssh.',
        '.hsesseSh.',
        '.ksSnnSsk.',
        '.sswwwwss.',
        '.ssvmmvss.',
        '..ssssss..',
        '...ssss...',
        '.yyyyyyyy.',
        '.YYyyyyYY.',
        'aaaYYyyaaa',
        'aaaaaYyaaa',
        'aaaaayYaaa',
        'aaaaaayaaa'] + ['aaaaaaaaaa'] * 5
FLAT = NEAR[:6] + ['.ssnNNnss.', '.ssnNNnss.', '.sswwwwss.', '.sswmmwss.', '..ssssss..'] + NEAR[11:]
BACK = ['...cccc...',
        '..cCCccc..',
        '..dddddd..',
        '..hssssh..',
        '..heSseh..',
        '..hsnnsh..',
        '..swwwws..',
        '..svmmvs..',
        '...ssss...',
        '..yyyyyy..',
        '.aaYyyYaa.',
        'aaaaaYyaaa',
        'aaaaaayYaa',
        'aaaaaaayaa'] + ['aaaaaaaaaa'] * 10
MAN = {0: 'back', 3: 'step', 5: 'near', 9: 'flat', 16: 'back'}
MIST = {0: 0, 9: 1, 10: 2, 12: 3, 23: 2, 31: 1}                       # how large the breath patch is
# the patch at its three sizes from column 49, row 34: r the thin rim, m the middle, t the thickest; o where his nose was
BREATH = {1: ['', '', '', '', '..rrr.rr...', '.rmmmmmmrr..', '..rrmmmmmr..', '.....rrrr...'],
          2: ['', '..rr...rrrr..', '.rmmmrttootmr', '.mttttttootmr', '.rmtttttttmr.', '..rmttttttmr.', '....rrmmmr...'],
          3: ['...rr...rrr..', '.rrmmrrmmmmrr', 'rrmmttttootmmr', 'rmmtttttoottmm', 'rrmtttttttttmr', 'rmmttttttttmmr', '.rrmmmmtttttmr', '...rr..rrmmrr.']}
AT = {'back': (54, 23), 'step': (54, 26), 'near': (54, 29), 'flat': (53, 30)}  # he stoops to the glass, and straightens up when he draws back


def neighbour(T, t):
    how = at_pose(MAN, t)
    far = {'back': 1.0, 'step': .5}.get(how, 0)
    C = dict(s=('nc_skinlight', 5.6 - .8 * far), S=('nc_skinlight', 6.4 - .8 * far), n=('nc_nosepink', 6.0 - .8 * far), N=('nc_nosepink', 7.0), m=('nc_skinlight', 3.8 - .4 * far), k=('nc_skinlight', 4.8 - .8 * far),
             e=('nc_hair', .4), h=('nc_railshine', 7.4 - far), w=('nc_railshine', 9.0 - 1.2 * far), v=('nc_railshine', 7.6 - 1.2 * far), c=('nc_ovenwall', 3.4 - .6 * far), C=('nc_ovenwall', 4.4 - .6 * far), d=('nc_ovenwall', 2.0),
             y=('nc_cloth_yellow', 4.4 - far), Y=('nc_cloth_yellow', 3.2 - far), a=('nc_slate', 2.6 - .4 * far))
    rows = {'back': BACK, 'flat': FLAT}.get(how, NEAR)
    x, y = AT[how]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if PANE[0] <= x + i <= PANE[2] and y + j <= PANE[3]:
                if ch in C:
                    T.dot(x + i, y + j, *C[ch])


def mist(im, t):
    """Breath on the pane: an uneven soft film, thin at its rim, with one clear spot where his nose was. Where his face touches the glass there is none."""
    n = at_pose(MIST, t)
    if not n:
        return
    on = box(*PANE)
    if t < 16:
        on &= ~box(54, 40, 61, 42)
        for j, row in enumerate(FLAT[:11]):
            on &= ~box(53 + len(row) - len(row.lstrip('.')), 30 + j, 52 + len(row.rstrip('.')), 30 + j)
    film = np.array(rgb('#B4C6DA'), float)
    for j, row in enumerate(BREATH[n]):
        for i, ch in enumerate(row):
            if ch != '.':
                m = on & box(49 + i, 34 + j, 49 + i, 34 + j)
                a = {'r': .22, 'm': .44, 't': .6, 'o': .42}[ch]
                im[m] = im[m] * (1 - a) + film * a


# ---- the oven: a plain steel box cut by the picture's edge, one wide window
def oven(T, t):
    r = YY + LIFT[0]
    T.put(box(0, 30, 16, 49), 'nc_railshine', whole(np.interp(r, (30, 48), (4.8, 3.4)), 2))
    T.put(box(0, 30, 16, 30), 'nc_railshine', 6.6)
    T.put(box(16, 31, 16, 49), 'nc_railshine', 2.4)
    T.put(box(0, 33, 14, 45), 'nc_railshine', 2.0)
    g = .5 + .5 * np.sin((t - 5) / 32 * 2 * np.pi)                                # one slow swell of light in the loop
    T.put(box(0, 34, 13, 44), 'nc_ovenglow', whole(np.interp(r, (34, 38, 44), (1.4, 2.6, 3.2)) + .9 * g, 2))
    # the pan inside, its right half: brown crust and pools of gold
    for y, a in ((38, 9), (39, 10), (40, 10), (41, 11), (42, 11), (43, 12)):
        T.put(box(0, y, a, y), 'nc_brownsugar', 1.8 + .5 * g + .4 * (y == 38))
        T.dot(a + 1, y, 'nc_railshine', 5.4)
    T.put(box(0, 44, 13, 44), 'nc_railshine', 6.6)
    for x, y, w, ph in ((-1, 40, 3, 0), (5, 40, 3, 11), (1, 43, 4, 20), (8, 43, 2, 6)):
        up = round(1 + np.sin((2 * t + ph) / 32 * 2 * np.pi)) / 2
        T.dot(x + 1, y - 2, 'nc_brownsugar', 1.4)
        for k in range(w):
            T.dot(x + k, y, 'nc_brownsugar', 4.4 + 1.2 * up)
            T.dot(x + k + 1, y - 1, 'nc_brownsugar', 5.2 + 1.8 * up + (1.4 if k == 1 else 0))
    T.put(box(1, 47, 13, 47), 'nc_railshine', 7.4)


# ---- the table and the pans
def table(T):
    r = YY + LIFT[0]
    d = np.hypot((XX - 30) / 1.6, (r - 52) * 1.2)
    T.put(box(0, TABLE, 63, FRONT - 1), 'nc_boatplank', whole(np.interp(d, (8, 18, 30), (4.6, 4.0, 3.2)), 2))
    T.put(box(0, TABLE, 63, TABLE), 'nc_boatplank', 3.0)
    T.put(box(0, FRONT, 63, FRONT), 'nc_boatplank', 5.6)
    T.put(box(0, FRONT + 1, 63, 80), 'nc_teakshade', 2.6)
    T.put(box(0, FRONT + 1, 63, FRONT + 1), 'nc_teakshade', 1.6)


PITCH, WIDE, DEEP = 28, 26, 10                                                          # from pan to pan along the table; the pan's width
HOME = 18                                                                     # the first column of the pan she works on
SLIDE = {0: 0, 24: 3, 25: 7, 26: 11, 27: 15, 28: 19, 29: 23, 30: 26, 31: 28}
# the dimples: column and row in the pan, in six groups that her fingers press one after another
DIMPLES = (((5, 2), (4, 5), (3, 8)), ((8, 3), (7, 6)), ((11, 2), (12, 5), (11, 8)), ((15, 3), (15, 7)), ((19, 2), (18, 5), (19, 8)), ((21, 3), (22, 6)))
EDGE = (0, 6, 10, 14, 17, 21, 26)                                             # where the butter and sugar of each group end
GRAIN = np.random.RandomState(7).rand(14, 40)


def pan(T, x0, pressed, filled, soft=0.0):
    """One wide shallow pan of dough, seen from slightly above; so many groups pressed, so many filled; soft: how far the butter has given way in the warmth."""
    y0 = 49
    for v in range(DEEP + 1):
        a = max(0, 3 - v // 3)
        b = WIDE - 1 - a
        for u in range(a, b + 1):
            x, y = x0 + u, y0 + v
            if v == 0:
                T.dot(x, y, 'nc_railshine', 6.4)
            elif v == DEEP:
                T.dot(x, y, 'nc_railshine', 7.6)
            elif u in (a, b):
                T.dot(x, y, 'nc_railshine', 5.8)
            elif u < EDGE[filled] - (v * 5 % 3 == 0):
                n = GRAIN[v, u]
                T.dot(x, y, 'nc_sugarfilm', 3.6 + (.5 if n > .75 else 0) - (.5 if n < .2 else 0))
            else:
                T.dot(x, y, 'nc_potatodough', 4.3 - .7 * (v == 1) + .4 * (v == DEEP - 1) + .5 * (((u - 9) / 6) ** 2 + ((v - 4) / 2.2) ** 2 < 1 or ((u - 18) / 3.4) ** 2 + ((v - 7) / 1.6) ** 2 < 1))
        T.dot(x0 + a - 1, y0 + v + 1, 'nc_boatplank', 3.4)
    for u in range(WIDE):
        T.dot(x0 + u, y0 + DEEP + 1, 'nc_boatplank', 1.8)
    for g, group in enumerate(DIMPLES):
        for i, (u, v) in enumerate(group):
            if g < filled:
                T.dot(x0 + u - 1, y0 + v, 'nc_sugarfilm', 2.4)
                T.dot(x0 + u, y0 + v, 'nc_butterpat', 7.0 - 4.8 * soft)
                if (g + i) % 3:
                    T.dot(x0 + u + 1, y0 + v, 'nc_butterpat', 5.0 - 3.2 * soft)
            elif g < pressed:
                T.dot(x0 + u, y0 + v, 'nc_potatodough', .4)
                T.dot(x0 + u + 1, y0 + v, 'nc_potatodough', 1.0)
                T.dot(x0 + u, y0 + v + 1, 'nc_potatodough', 7.0)
                T.dot(x0 + u + 1, y0 + v + 1, 'nc_potatodough', 6.4)


def pans(T, t):
    s = at_pose(SLIDE, t)
    pressed = min(6, t // 2 + 1)
    filled = min(6, max(0, (t - 3) // 2))
    pan(T, HOME - PITCH - s, 6, 6, 1)
    pan(T, HOME - s, pressed, filled, float(np.clip((t - 13) / 10, 0, 1)))
    pan(T, HOME + PITCH - s, 0, 0)
    pan(T, HOME + 2 * PITCH - s, 0, 0)


def things(T, art):
    """What stands before the pans: brown sugar in a bowl, butter on a dish."""
    T.sprite(['..rRr....', '.rRrrRr..', 'xxxxxxxxx', '.XxxxxxX.', '..XXXXX..'], 1, 64, dict(r=('nc_brownsugar', 2.8), R=('nc_brownsugar', 4.2), x=('nc_glaze', 5.6), X=('nc_glaze', 3.6)))
    T.sprite(['..BBBB.b..', '..bbbbbbb.', 'wwwwwwwwww', '.vvvvvvvv.'], 51, 64, dict(B=('nc_butterpat', 7.4), b=('nc_butterpat', 5.0), w=('nc_kerchief', 7.0), v=('nc_kerchief', 4.0)))
    if art:                                                                   # the shelf under the table: potatoes in a box, a stack of clean pans
        T.put(box(3, FRONT + 3, 60, 80), 'nc_teakshade', .8)
        T.sprite(['...oOo...oo...', '.OOodoOOodoOo.', 'oOoodOOoodOOod', 'xxxxxxxxxxxxxx', 'XXXXXXXXXXXXXX'], 8, 72, dict(o=('nc_potato', 3.6), O=('nc_potato', 5.0), d=('nc_potato', 1.2), x=('nc_teakshade', 5.4), X=('nc_teakshade', 4.4)))
        for y, a, b in ((71, 33, 56), (69, 32, 55), (67, 34, 57)):
            T.put(box(a, y, b, y), 'nc_railshine', 5.0)
            T.put(box(a + 1, y + 1, b - 1, y + 1), 'nc_railshine', 2.6)


# ---- arms: two bones of one length
def joint(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def bone_line(T, a, b, wide, ramp, tone, dark):
    """A sleeve: a line as thick as `wide`, its lower or left edge darker."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = max(1e-6, float(np.hypot(dx, dy)))
    r = YY + LIFT[0]
    k = np.clip(((XX - a[0]) * dx + (r - a[1]) * dy) / n ** 2, 0, 1)
    ox, oy = XX - a[0] - k * dx, r - a[1] - k * dy
    d = np.hypot(ox, oy)
    T.put(d <= wide / 2, ramp, tone)
    T.put((d <= wide / 2) & (oy * .8 - ox * .5 > wide / 2 - 1.1), ramp, dark)


BONE = 6.3
ARMS = []


def arm(T, a, c, side, far=0.0):
    """A long pale blue sleeve from shoulder a to wrist c, with an elbow and a lighter cuff."""
    b = joint(a, c, BONE, side)
    ARMS.append((a, b, c))
    bone_line(T, a, b, 3.4, 'nc_shirt', 6.6 - far, 5.0 - far)
    bone_line(T, b, c, 3.0, 'nc_shirt', 6.8 - far, 5.0 - far)
    d = np.hypot(XX - c[0], YY + LIFT[0] - c[1])
    T.put(d <= 1.5, 'nc_shirt', 8.4 - far)


SKIN = 'nc_skinwalnut'
HANDS = {'press': ['.sSS.', 'sSSSs', 'sSsSs', 's.s.s'], 'drop': ['.sSS', 'sSSS', 'sSsS', '.s.s'], 'grip': ['.SSS.', 'sSsSs', 's.s.s'],
         'open': ['..Ss.', '.SsSs', '.SsSs', 'sSsSs', 'SSSSS', '.SSSs']}


def hand(T, x, y, kind, far=0.0):
    """A hand of its own shape; (x, y) is its first column and its last row."""
    T.sprite(HANDS[kind], x, y, dict(S=(SKIN, 6.0 - far), s=(SKIN, (4.4 if kind == 'open' else 4.8) - far)))


# ---- the baker. k kerchief, K its shade, h hair, s skin, S lit, n nose, m mouth, e eye
HEAD = {'down': ['...kkkk...',
                 '.kkkkkkkh.',
                 '.kkkkkkhhS',
                 'KkkkkkhhsS',
                 'Kkkkkhhsss',
                 '.KkkhhsssS',
                 'tKKhhqsses',
                 't.hhqsssssn',
                 '..hhsssssS',
                 '....sssmmS',
                 '....ssssS.']}
HEAD['up'] = HEAD['down'][:5] + ['.Kkkhhsses', 'tKKhhqssss', 't.hhqsssssn', '..hhsssmmS', '....sssssS', '....ssss..']
HEAD['laugh'] = HEAD['down'][:5] + ['.Kkkhhszzs', 'tKKhhqssss', 't.hhqsmsssn', '..hhsssmmS', '....sssssS', '....ssss..']
FACE = {0: 'down', 17: 'up', 18: 'laugh', 23: 'up', 24: 'down'}


def left(t):
    return t >= 25


def spot(t):
    """Where her body stands: the first column of her trunk. She walks along the pan with the work, and back with the next one."""
    return at_pose({0: 15, 6: 17, 7: 19, 8: 20, 9: 21, 10: 23, 11: 24, 12: 25, 14: 26, 22: 27, 23: 28, 24: 29, 25: 28, 26: 27, 27: 25, 28: 23, 29: 21, 30: 19, 31: 17}, t)


def lean(t):
    return 2 if t < 17 else 0


def group_x(g):
    u = [c for c, _ in DIMPLES[g]]
    return HOME + sum(u) / len(u) + .5


def far_hand(t):
    """Wrist and kind of the hand that presses, later the one that says five and helps the pans along."""
    if t < 12:
        x = group_x(t // 2)
        return (x, 49 if t % 2 == 0 else 46), 'press'
    if t < 19:
        return (41, 47), 'grip'
    if t in (19, 23):
        return (spot(t) + 16, 43), 'open'
    if t < 23:
        return (spot(t) + 16, 40), 'open'
    return (((40 if left(t) else 49) - at_pose(SLIDE, t)), 47), 'grip'


def near_hand(t):
    if t < 4:
        return (12, 47), 'grip'
    if t < 16:
        x = group_x(t // 2 - 2)
        return (x, 45 - (t % 2)), 'drop'
    if t < 24:
        return (35, 47), 'grip'
    return (((49 if left(t) else 40) - at_pose(SLIDE, t)), 47), 'grip'


def shoulders(t):
    x = spot(t) + lean(t) // 2
    return ((x + 7.5, 40.0), (x + 2.0, 40.0)) if left(t) else ((x + 2.5, 40.0), (x + 8.0, 40.0))


TRUNK = ['....bbbbbb..',
         '..bbbbbPbbb.',
         '.dbbbbbPbbbb',
         '.dbbbbbPPPPb',
         '.dbbbbbpPPPb',
         '.dbbbbbpPPPb',
         '.dbbbbbpPPPp',
         'PPdbbbbpPPPp',
         'PPppppppPPPp',
         'p.pppppppPPp',
         'p.pppppppPP.']


def trunk(T, t):
    """Her shirt and the apron on it: a bib with an upright edge, a strap over the shoulder, the bow at the back of the waist."""
    x, by = spot(t), lean(t)
    C = dict(b=('nc_shirt', 6.2), d=('nc_shirt', 4.6), p=('nc_apron', 3.6), P=('nc_apron', 4.6))
    for j, row in enumerate(TRUNK):
        T.sprite([row[::-1] if left(t) else row], x - (not left(t)) + round(by / 2 * (1 - j / 11)), 37 + j, C)


def strap(T, t):
    """The strap of the bib, close to her neck, where it goes over the shoulder."""
    x = spot(t) + lean(t) // 2 + (6 if left(t) else 4)
    for y in (37, 38, 39):
        T.dot(x, y, 'nc_apron', 4.6)


def head(T, t):
    x, by = spot(t), lean(t)
    how = at_pose(FACE, t)
    H = dict(k=('nc_kerchief', 7.6), K=('nc_kerchief', 5.4), t=('nc_kerchief', 6.6), h=('nc_hair', .6), s=(SKIN, 5.2), S=(SKIN, 5.9), n=(SKIN, 5.7), q=(SKIN, 4.6), m=(SKIN, 4.0), z=(SKIN, 3.2), e=('nc_hair', 0))
    rows = [row.ljust(11, '.') for row in HEAD[how]]
    if left(t):
        rows = [row[::-1] for row in rows]
    T.sprite(rows, x + (-2 if left(t) else 1 + by), 38 + by // 2, H)


def reach(T, t, near):
    """One arm and its hand. The far arm passes behind her body, the near one before it."""
    (c, kind), a, dim = (near_hand(t), shoulders(t)[0], 0) if near else (far_hand(t), shoulders(t)[1], 1.2)
    # the elbow hangs below the arm; when the hand is close under the shoulder it points out behind her
    ends = [joint(a, c, BONE, k)[1] for k in (1, -1)]
    out = kind != 'open' and abs(c[0] - a[0]) < 5.5
    side = (-1 if left(t) else 1) if out else (1 if kind == 'open' or ends[0] > ends[1] else -1)
    arm(T, a, c, side, dim)
    x, y = round(c[0]), round(c[1])
    if kind == 'open':
        hand(T, x - 2, y - 1, kind)
    else:
        hand(T, x - 2, y + {'press': 5, 'drop': 4, 'grip': 3}[kind], kind, dim * .6)
    if kind == 'drop':
        for dx, dy, s in ((0, 5, 3.0), (2, 6, 4.6), (-1, 6, 4.0)):
            T.dot(x + dx, y + dy + t % 2, 'nc_brownsugar', s)


def scene(p, art):
    t = (p + START) % BEATS
    LIFT[0] = UP[art]
    ARMS.clear()
    T = Tones()
    wall(T, art)
    lamp(T, art)
    window(T)
    neighbour(T, t)
    oven(T, t)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mist(im, t)
    T = Tones()
    sill(T)
    table(T)
    pans(T, t)
    things(T, art)
    reach(T, t, False)
    trunk(T, t)
    head(T, t)
    reach(T, t, True)
    strap(T, t)
    T.lay(im)
    return im


START = 10                                                                    # the pose of the story that opens the film


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sugar cake')


if __name__ == '__main__':
    walls = {'the wall': [(y, pk.shade('nc_bakerydawn', s)) for y, s in ((0, .6), (12, 1.4), (25, 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
