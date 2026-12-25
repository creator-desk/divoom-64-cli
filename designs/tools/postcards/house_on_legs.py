"""house-on-legs: a small white house with a red roof stands on thin iron legs in the middle of the bay at sunrise, and on its rail the cormorants hang out their wings; the opener of the Maryland series, for 1 May 2028, on a 64x64 LED panel.

The picture. Wide, pale, still water just after sunrise. The sun stands low at the left; small clouds drift past it. In the middle of nothing stands the lighthouse of Thomas Point Shoal: a six-sided white cottage with three of its sides in view, a red metal roof with dormers, a black lantern on top, all of it on iron columns with thin crossed rods and water between them. Three cormorants sit on the rail with room between them. A woman in a yellow oilskin goes round the house in a small teal boat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A little cloud slides over the sun. The light leaves the water first and the roof last, because what stands high sees over the cloud for longer. The woman loses it before anybody, takes in her arms and starts the motor; then one bird after another folds up, left to right, like washing brought in before rain. She goes round behind the house, small between its legs. The cloud passes. The lantern has never lost the light; now the red roof has it, then the wall, then the rail, and the birds hang out their wings again, one after another. She comes round the front, looks up, lets the boat lie, and as the fourth in the row hangs out her own two wet yellow sleeves to drip, arms level from the shoulder and the wet sleeves hanging from the elbows, as the birds hold their wings. The bird above her bends its head to look.

How the loop closes. The clouds are a row of like ones, 32 columns apart, drifting one column a pose: after 32 poses the next cloud stands where the first one stood, so the sky is the same again and no cloud has come back or vanished. The light follows the cloud, the wings follow the light, and the boat has gone once round the house and lies where it lay.

The face. The light text pair stands on the deep upper sky, which runs up fast to the pale light over the horizon. The house moves to the right so that only the lantern stands beside the date, three clear columns from its longest text; the lantern has the sun in every pose, so nothing changes there. The art version puts the house in the middle, nine rows higher, with more water in front.

Facts, each from a page that was read. National Park Service, National Historic Landmark nomination of the Thomas Point Shoal Light Station: a hexagonal cottage of one and a half storeys, 18 feet on a side and 35 feet across, built in 1875 on seven wrought-iron screwpiles, one in the middle and six round it at 60 degrees, the outer columns leaning inward; 2-inch tie rods cross in every face; the gallery stands out 5 feet all round; painted white with a red roof and drab olive trim; six dormers, one to a side; an octagonal lantern with six panes, painted black. United States Lighthouse Society: the light is 43 feet above mean high water (another page of the same society says 48). University of Maryland Center for Environmental Science: double-crested cormorants pass through the bay northward from March to May, do not oil their feathers as ducks do, and stand with spread wings on rocks, piers and bollards to dry. National Park Service, Channel Islands National Park, double-crested cormorant: 33 inches long, about four feet across the wings, which are not waterproof and are spread to dry after a dive. U.S. Naval Observatory table published by the Maryland Department of Natural Resources: at Baltimore the sun rises at 6:08 on the first of May; a sun-path table for Annapolis gives the east-north-east for that month.

Sizes, at 2.4 px to the metre for the house. Cottage 29 px for 10.7 m (25.7 at that scale: a tenth too wide, or the birds had no room); rail 33 px for 13.7 m; the middle of the lantern's glass 31 rows above the water for 13.1 m; deck 11 rows up, about 4.6 m, taken from the proportions, as no page gave it. Cormorants 5 or 6 rows high and 6 or 7 px across the open wings: life would be 2 and 3, so they are two to three times too large, or nobody could see a wing. The boat goes round at nine metres: 3.5 px to the metre in front, 1.6 behind the house; hull 14 px, 4 m; she shows 7 rows above the rim where life would show 3 or 4, about twice too large, or her sleeves could not answer the wings.

Where it departs from them. Seven columns are seen as five, because two pairs stand one behind the other. The icebreaker, the piled stones, the privy, the store and the boat davits are left out, and the level frame just above the water too, because with an upright it makes a cross. The far shore is a thread. The sun is seen beside the house from the south-west.

Set here for the series: the ramps `md_*` listed below as new, both text pairs, the light pair on the deep sky over the bay; `house` with a light that has a lowest row, `birds` with a state per bird, `boat` on a round in true perspective.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'house-on-legs'
FRAMES, SPEED = 48, 200
META = {"title": "The House on Legs", "category": "nature",
        "description": "Sunrise on the Chesapeake Bay, and a small white house with a red roof stands on thin iron legs in the middle of the water: the old lighthouse on Thomas Point Shoal in Maryland. The light comes down from the roof to the rail, and one cormorant after another hangs out its wet wings like washing on a line. A woman in a small boat stops below and hangs out her own dripping yellow sleeves. Then a cloud takes the sun, and the washing comes in. "
                       "#maryland #chesapeake #lighthouse #cormorant #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- new in this series
    'md_bayveil': pk.make_ramp(['#0E2E42', '#1F4E62', '#5B8C9A', '#A9C6C2', '#EDE4BC', '#FFF8DE']),
    'md_stillbay': pk.make_ramp(['#1C3E50', '#3C6C7C', '#7AA6AE', '#B3CFCC', '#DCE8DA', '#FFF9E2']),
    'md_silverforenoon': pk.make_ramp(['#1C4468', '#3A6C94', '#7299B8', '#A9C3D2', '#D6E2E4', '#FAFCF6']),
    'md_goldevening': pk.make_ramp(['#1E3658', '#4A5A78', '#9A8A8C', '#E2AE78', '#FFD98A', '#FFF8D8']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_cheekorange': pk.make_ramp(['#6A2A14', '#B4500E', '#EE8414', '#FFB040', '#FFD890', '#FFF4D8']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('md_bayveil', 'md_stillbay', 'md_silverforenoon', 'md_goldevening',)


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


# ---- the plan, in the rows of the face version: horizon, waterline of the legs, middle column of the house; the art version lifts all of it and moves the house to the middle
HORIZON, FOOT = 50, 56
LIFT = {False: 0, True: 9}
HOUSE = {False: 47, True: 35}
SUN = 9
START = 6                                                                    # the loop is shown from here on: everybody's washing is out


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the light: the last row of the house that has the sun, pose by pose. It goes up as a small cloud covers the sun and comes down again when the cloud has passed
LIGHT = {0: 56, 11: 51, 12: 47, 13: 44, 14: 41, 15: 37, 16: 33, 17: 29, 18: 27, 23: 29, 24: 32, 25: 35, 26: 38, 27: 41, 28: 45, 29: 50, 30: 56}


def glow(p):
    """How much of the sun is out, 0 to 1."""
    return (at_pose(LIGHT, p) - 27) / 29.0


SKY = {False: ((0, .6), (12, .9), (25, 1.6), (31, 3.0), (38, 4.8), (45, 6.6), (50, 7.8)), True: ((0, 1.4), (10, 2.4), (24, 4.2), (33, 5.9), (41, 7.8))}
#        a small low cloud: rows above the horizon, its left end, its length; one like it follows every 32 columns
CLOUD = ((6, 5, 6), (5, 2, 12), (4, 0, 17), (3, 1, 17), (2, 3, 12))


def sky(T, p, art):
    h = HORIZON - LIFT[art]
    T.put(YY < h, 'md_bayveil', whole(np.interp(YY, *zip(*SKY[art])), 4))
    # the first light spreads from the sun along the horizon
    near = np.hypot((XX - SUN) / 2.2, YY - h)
    T.lift((YY < h) & (near < 15), whole(np.clip(1.5 - .1 * near, 0, 2), 4))
    disc = np.hypot(XX - SUN, YY - h + 2.6)
    T.put((disc < 4.3) & (YY < h), 'md_goldevening', 8.0)
    T.put((disc < 3.3) & (YY < h), 'md_goldevening', 9.6)
    for k in range(-1, 3):
        for up, x, w in CLOUD:
            x0 = x + p - 17 + 32 * k
            on = (YY == h - up) & (XX >= x0) & (XX < x0 + w)
            T.put(on, 'md_wadsilver', whole(np.clip(3.4 + .3 * (up < 3) + 1.0 * (up == 6) + .09 * np.abs(XX - SUN), 0, 7.0), 2))


def water(T, p, art):
    h = HORIZON - LIFT[art]
    d = YY - h
    wet = d >= 0
    slow = .5 * np.sin(d * 1.15 + 1.1 * np.sin(XX / 13.0 + d * .5))
    T.put(wet, 'md_stillbay', whole(np.interp(d, (0, 2, 6, 12, 24), (6.8, 6.2, 5.5, 4.7, 3.8)) + .5 * slow, 2))
    T.put(wet & (d < 1), 'md_stillbay', 5.0)
    # the far shore, a thread
    T.put((YY == h - 1) & (XX > 20) & (XX < 64) & (vn(XX / 7.0, 0 * XX, 1.0, 3) > .35), 'md_silverforenoon', 4.4)
    # the sun's path: short dashes, wider toward us
    g = glow(p)
    on = wet & (d > 0) & (d % 2 == 1) & (np.abs(XX - SUN - 1.2 * np.sin(d * 1.7)) < 1.4 + .24 * d) & (vn(XX / 2.4, d * 1.3, 1.0, 12) < .62)
    T.put(on, 'md_stillbay', whole(6.6 + 2.4 * g, 2))
    # the legs upside down in the water, broken by the slow swell
    c = HOUSE[art]
    e = YY + LIFT[art] - FOOT
    T.lift((e > 0) & (e < 13) & (np.abs(XX - c + 1.6 * np.sin(e * 1.3)) < 15.5 - .2 * e), -.5)
    for at in (-13, -6, 0, 6, 13):
        T.put((e > 0) & (e < 9) & (XX == c + at + np.round(.7 * np.sin(e * .9 + at))) & (e % 4 != 3), 'md_stillbay', whole(3.0 + .2 * e, 2))
    T.lift((e >= 12) & (np.abs(XX - c + 2.5 * np.sin(e * 1.9)) < 15 - 2.0 * (e % 2)), .5 + .4 * g)


ROD = (1, 1, 2, 2, 3, 4, 4, 5, 5)


# ---- the house, 2.4 pixels to the metre: everything is given as columns from its middle and rows of the face
def house(T, p, art):
    c, up = HOUSE[art], LIFT[art]
    u, y = XX - c, YY + up
    a = np.abs(u)
    sun = y <= at_pose(LIGHT, p)
    side = np.where(u < -7, 1, np.where(u <= 7, 0, -1))                      # the left wall looks at the sun, the right one away from it
    # legs: seven iron columns, two pairs of them one behind the other; thin rods cross between them
    leg = (y >= 47) & (y <= FOOT)
    k = y - 47
    for lo in (0, 6):
        for j, q in enumerate(ROD):
            T.put((y == 47 + j) & ((a == lo + q) | (a == lo + 6 - q)), 'md_steel', 5.4)
    for at in (0, 6, 12):
        T.put(leg & (a == at + (k > 6) * (at == 12)), 'md_iron', np.where(sun, 3.6, 1.8))
    # deck and its beam
    T.put((y == 45) & (a <= 16), 'md_wadsilver', np.where(sun, 7.6, 3.6))
    T.put((y == 46) & (a <= 15), 'md_steel', 2.0)
    # walls, a door, two windows
    wall = (y >= 36) & (y <= 44) & (a <= 14)
    T.put(wall, 'md_wadsilver', np.where(sun, 8.2 + .8 * side, 4.2 + .4 * side))
    T.put(wall & (a == 7), 'md_wadsilver', np.where(sun, 7.0, 3.6))
    T.put((u >= -1) & (u <= 1) & (y >= 39) & (y <= 43), 'md_mosswool', np.where(sun, 4.4, 2.8))
    # roof: three of its six sides, eaves a row lower at the far corners
    half = np.interp(y, (28, 30, 32, 34, 35), (4.4, 7.0, 10.4, 14.4, 16))
    inner = np.interp(y, (28, 35), (2.4, 8))
    roof = (y >= 28) & (y <= 35) & (a <= half)
    T.put(roof | ((y == 36) & (a >= 9) & (a <= 16)), 'md_paint_red', np.where(sun, np.where(a <= inner, 6.0, np.where(u < 0, 7.0, 4.8)), np.where(a <= inner, 3.2, np.where(u < 0, 3.6, 2.6))))
    # dormers, one to each side of the roof
    for x0, x1, w in ((-2, 2, 0), (-12, -9, -10), (9, 12, 10)):
        T.put((u >= x0) & (u <= x1) & (y >= 31) & (y <= 34), 'md_wadsilver', np.where(sun, 8.2 + .6 * np.sign(-w), 4.2))
        T.put((u >= x0) & (u <= x1) & (y == 31), 'md_paint_red', np.where(sun, 5.2, 2.4))
        T.put((np.abs(u - w) <= (w == 0)) & (y >= 32) & (y <= 33), 'md_mosswool', np.where(sun, 3.4, 2.2))
    # lantern: black iron and six panes, highest of all and always in the light
    T.put((y == 27) & (a <= 4), 'md_steel', 2.0)
    T.put((y >= 24) & (y <= 26) & (a <= 2), 'md_steel', 1.6)
    T.put((y >= 24) & (y <= 25) & (a <= 1), 'md_goldevening', np.where(u < 1, 9.4, 8.0))
    T.put((y == 23) & (a <= 1), 'md_steel', np.where(u < 0, 3.4, 2.4))
    T.put((y >= 21) & (y <= 22) & (a == 0), 'md_steel', 3.4)


def rail(T, p, art):
    c, up = HOUSE[art], LIFT[art]
    u, y = XX - c, YY + up
    a = np.abs(u)
    sun = y <= at_pose(LIGHT, p)
    T.put((y == 43) & (a <= 16), 'md_wadsilver', np.where(sun, 9.4, 5.2))
    T.put((y == 44) & (a <= 16) & (a % 2 == 0), 'md_wadsilver', np.where(sun, 8.8, 4.8))


# ---- the cormorants: no two alike, seven columns with the body in the fourth, the last row on the rail. An open wing is a cloth on a line: one level row joins both, two columns hang from it with wall between them and the body, the outer one a step darker, the hem ragged
INK = {'k': ('md_steel', .4), 'v': ('md_darkwood', 5.0), 'V': ('md_darkwood', 4.0), 'b': ('md_cheekorange', 5.0)}
BIRD = [{'shut': ['...kb..', '...k...', '..kk...', '..kk...', '..k....'], 'half': ['...kb..', '.Vvkv..', '.VvkvV.', '.V.kvV.', '...k.V.', '...k...'],
         'open': ['...kb..', 'VvvkvvV', 'Vv.k.vV', 'Vv.k.vV', 'V..k..V', '...k...']},
        {'shut': ['..bk...', '...k...', '...kk..', '...kk..', '...kk..', '....k..'], 'half': ['..bk...', '..vkvV.', '.VvkvV.', '.Vvk.V.', '.V.k...', '...k...'],
         'open': ['..bk...', 'VvvkvvV', 'Vv.k.vV', 'Vv.k.vV', '.v.k.v.', '...k...'], 'look': ['.bkk...', 'VvvkvvV', 'Vv.k.vV', 'Vv.k.vV', '.v.k.v.']},
        {'shut': ['...kb..', '..kk...', '..kk...', '..k....'], 'half': ['...kb..', '.Vvk...', '.VvkV..', '.VvkV..', '..vk...', '...k...'],
         'open': ['...kb..', 'Vvvk...', 'Vv.kvV.', 'Vv.kvV.', 'V..k.V.', '...k...']}]
PERCH = (-16, -6, 8)
#       what each of them does from which pose on; the second, above the boat, bends its head to see who is hanging out sleeves down there
DOES = ({0: 'open', 14: 'half', 15: 'shut', 28: 'half', 29: 'open'}, {0: 'open', 4: 'look', 10: 'open', 15: 'half', 16: 'shut', 29: 'half', 31: 'open'}, {0: 'half', 2: 'open', 16: 'half', 17: 'shut', 31: 'half'})


def birds(T, p, art):
    c, up = HOUSE[art], LIFT[art]
    for x, rows, does in zip(PERCH, BIRD, DOES):
        T.sprite(rows[at_pose(does, p)], c + x - 3, 42 - up, INK)


# ---- the boat, on a round of nine metres about the house, drawn in four views
HULL = {'r': ('md_wadsilver', 7.6), 'G': ('md_cloth_teal', 3.4), 'g': ('md_cloth_teal', 2.2), 'o': ('md_steel', .8), 'm': ('md_steel', 8.6), 'M': ('md_steel', 6.6),
        'h': ('md_hair', .8), 'y': ('md_cloth_yellow', 6.0), 'Y': ('md_cloth_yellow', 4.6), 's': ('md_skinolive', 5.4)}
#       the motor is a grey cowl above the stern, its shaft going down behind the boat
NEAR = ['mm...............', 'mM..............r', '.orrrrrrrrrrrrrr.', '.o.GGGGGGGGGGGGG.', '.o..ggggggggggg..']
#       she sits two columns from the motor: steering, in profile; then from behind, looking up at the birds. Two bones to an arm and about five pixels from the shoulder to the hand in every pose; from the elbow down a wet sleeve two pixels wide
HER = {'steer': ['.....hhh.....', '.....hhs.....', '.....hhs.....', '.....yyyY....', 's..YYyyy.Y...', '.YY..yyy..YYs', '.....yyyy....'],
       'up': ['.......hh....', '......hhh....', '......hhh....', '.....YyyyY...', '...YY.yyy.YY.', '...YY.yyy.YY.', '....s.yyy.s..'],
       'half': ['.......hh....', '......hhh....', '......hhh....', '....YYyyyYY..', '..YYY.yyy.YYY', '..YY..yyy..YY', '...s..yyy..s.'],
       'open': ['.......hh....', '......hhh....', '......hhh....', '..YYYYyyyYYYY', '..YY..yyy..YY', '..YY..yyy..YY', '...s..yyy..s.']}
AWAY = ['....hh...', '...hhh...', '...hhh...', '..YyyyY..', 'YY.yyy.YY', 'Y.mmyy..Y', '.sMMrrrs.', '.GoGGGGG.', '..ogggg..']
FAR = ['....hh', '....yy', '...yyy', 'rrrrrr', '.GGGGg']
COME = ['....hh...', '...hhs...', '...hhs...', '..Yyyy...', '.YYyyyYr.', 'mms.yy.s.', 'mMrrrrrr.', '.oGGGGGG.', '.o.ggggg.']
#       pose: how far round it is, in turns of a circle (0 in front of us, .25 at the right, .5 behind the house); it lies still from pose 1 to 12
ROUND = {0: 1.0, 13: .008, 14: .025, 15: .051, 16: .082, 17: .127, 18: .255, 19: .328, 20: .386, 21: .441, 22: .493, 23: .546, 24: .6, 25: .657, 26: .723, 27: .855, 28: .909, 29: .942, 30: .966, 31: .983}


def boat(p, art):
    """Where the boat floats at pose p: column, row, and its place on the round."""
    t = at_pose(ROUND, p) % 1
    s = 53 / (24 - 9 * np.cos(2 * np.pi * t))                                # pixels to the metre at its distance; the house stands at 2.2 to 2.4
    return int(round(HOUSE[art] + 9 * s * np.sin(2 * np.pi * t))), int(round(HORIZON - LIFT[art] + 2.73 * s)), t


def draw_boat(T, p, art):
    x, y, t = boat(p, art)
    if x > 61:                                                               # whole or gone at the edge
        return
    if ROUND.get(p) and p > 13:                                              # its wake
        for i, (u, v, w) in enumerate(((3, 1, 5), (6, 2, 4), (10, 1, 3)) if t < .1 or t > .88 else ((4, 1, 3),)):
            away = 1 if .3 < t < .7 else -1
            x0 = x + away * u - (w if away < 0 else 0) - (9 if t < .1 or t > .88 else 0)
            T.put((YY == y + v - 1) & (XX >= x0) & (XX < x0 + w), 'md_stillbay', 8.0 - .4 * i)
    if t < .1 or t > .88:
        x -= 8
        T.put((YY == y + 1) & (XX > x + 1) & (XX < x + 14), 'md_stillbay', 2.6)
        T.sprite(NEAR, x, y, HULL)
        T.sprite(HER[at_pose(HERS, p)], x + 2, y - 2, HULL)
        if HERS_OUT[0] <= p <= HERS_OUT[1]:                                  # what drips from the sleeves
            T.dot(x + 5, y - 1 + p % 2, 'md_stillbay', 10)
            T.dot(x + 13, y - p % 2, 'md_stillbay', 10)
    elif t < .3:
        T.sprite(AWAY, x - 4, y, HULL)
    elif t < .7:
        T.sprite(FAR, x - 3, y, HULL)
    else:
        T.sprite(COME, x - 4, y, HULL)


HERS_OUT = (3, 10)
HERS = {0: 'steer', 1: 'up', 2: 'half', 3: 'open', 11: 'half', 12: 'steer'}


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    sky(T, p, art)
    water(T, p, art)
    behind = .25 < boat(p, art)[2] < .75
    if behind:
        draw_boat(T, p, art)
    house(T, p, art)
    birds(T, p, art)
    rail(T, p, art)
    if not behind:
        draw_boat(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the house on legs')


if __name__ == '__main__':
    skies = {'the sky over the bay': [(y, pk.shade('md_bayveil', s)) for y, s in ((0, .6), (24, 1.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
