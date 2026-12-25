"""turtle-hospital: two volunteers lift a loggerhead off the scales, and it swims in the air with great dignity, so that nobody can read its weight; Weighing Day, for the North Carolina series, 7 April 2029, on a 64x64 LED panel.

The picture. A sea turtle hospital on Topsail Island in plain daylight: a deep blue wall above, a clean pale one below, two round blue tanks of water. In the middle, seen from in front and a little from above, a loggerhead: a broad reddish brown shell of plates with a paler rim, a big round brown head that tapers to a horn brown beak, a pale jaw and throat, front flippers as long as oars. A young man with black curls and a navy shirt holds the edge of its shell on one side, a woman with short white hair and a coral shirt on the other, both in pale mint gloves. Under it stands a low spring scale with a half round dial, flat side down, two marks and one needle that rests at the far left.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). They straighten their knees and backs, the turtle leaves the plate, the needle drops back, and at once it swims: up, out, down and back, slow and grand, getting nowhere. In the tank on the left a head comes up with its first full stroke, in the one on the right with the second. They set it down. The needle swings over, trembles and finds its weight, the two let go and look, the turtle shuts its eyes. Then comes one stroke more: it pushes itself up on its flippers by a hand's breadth, and the needle runs back. Nobody can weigh a turtle that is swimming. The two look at each other and laugh.

How the loop closes. The needle did find its place again, but by then nobody was looking. The heads go under one after the other, the hands go back to the shell, and they lift it once more, to do it properly this time.

The face. Clock and date stand on the plain blue wall in the light text pair; everything that moves lies from row 29 down. The art version stands seven rows higher and has a wide window over the tanks, with the sea and a dune, and a bucket on the floor.

Facts, each from a page that was read. NOAA Fisheries: adults weigh 200 to 350 pounds; a reddish brown upper shell, a pale yellowish lower one, a large head with powerful jaws; like all sea turtles they must come to the surface to breathe. Wikipedia on the loggerhead: a shell 70 to 95 cm long, five plates down the middle and five pairs beside them, 11 or 12 pairs round the rim, skin from yellow to brown. NOAA's handling instructions: hold both sides of the shell, never lift by the flippers. A talk on restraint at the yearly meeting of WIDECAST: at least two people for most turtles, and one lifter for every 40 pounds at the least. The Marine Turtle Specialist Group's chapter on rehabilitation: lift by both sides of the shell; weigh twice a week. The U.S. Fish and Wildlife Service's conditions of care: for a shell above 65 cm a tank with a surface of nine shell lengths by two shell widths, and 1.2 m of water.

Sizes. The two stand 29 px tall, about 17 px to the metre; bent over the plate they are 27. Each arm is 9.4 px from shoulder to wrist in every pose, two bones of 4.7. The shell is 23 px wide.

Where it departs from them. By the rule of 40 pounds two people may lift a turtle of some 36 kg, so this is a young one; a grown one needs five or more. It is drawn about twice as large as life beside them, because it is the one the picture is about. The tanks, 29 px across, would be 1.7 m where they should be 2.5 to 4: they are drawn smaller than life, and only two of many. Of the plates beside the middle three on each side are drawn, and the rim without its joints. A real scale for turtles is a flat plate with a figure on a screen; the dial is ours, so that the joke can be read across a room. The people, the room and the turtle are our own and copy no real ones, and nothing carries any writing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'turtle-hospital'
FRAMES, SPEED = 48, 200
META = {"title": "Weighing Day", "category": "nature",
        "description": "Weighing day in a sea turtle hospital on Topsail Island. Two volunteers lift a young loggerhead off the scales, and at once it swims: slow, grand strokes through plain air, getting nowhere. In the blue tanks behind, a head comes up with each stroke. They set it down, the needle finds its weight, and then comes one stroke more. Nobody can weigh a turtle that is swimming. Once again, please. "
                       "#northcarolina #seaturtle #loggerhead #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_dunesky': pk.make_ramp(['#123674', '#1C549E', '#3C82C4', '#7EB6DC', '#BEDEE6', '#F4F8EE']),
    'nc_jockeysand': pk.make_ramp(['#64546C', '#987E7C', '#C6A88C', '#E6CCA4', '#F6E4C4', '#FFF8E8']),
    'nc_soundwater': pk.make_ramp(['#123A5C', '#1C6486', '#3E92AA', '#80BEC6', '#BEE0D8', '#F2FAEE']),
    'nc_duneoats': pk.make_ramp(['#2E3E30', '#566634', '#889044', '#BCB864', '#E6DC9C', '#FBF8DA']),
    'nc_clinicwall': pk.make_ramp(['#2C465C', '#567890', '#8EACB8', '#C2D6D4', '#E8F0E8', '#FEFEF8']),
    'nc_tankblue': pk.make_ramp(['#0A284E', '#104E84', '#2080B4', '#58B4D2', '#A6DEE4', '#EEFCF8']),
    'nc_loggerhead': pk.make_ramp(['#26161C', '#56302A', '#8E5636', '#C08850', '#E8C488', '#FCF0D0']),
    'nc_turtleskin': pk.make_ramp(['#4A3430', '#846246', '#B8925C', '#DEC088', '#F4E4BE', '#FFFCEE']),
    'nc_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'nc_mintglove': pk.make_ramp(['#1E5A4C', '#3E9A80', '#74CCA8', '#A6E8C8', '#D2F8E2', '#F6FFF8']),
    'nc_scaleband': pk.make_ramp(['#5A3E1E', '#A07A2E', '#DDB04A', '#F2D070', '#FBE8A8', '#FFFAE4']),
    'nc_navyshirt': pk.make_ramp(['#0A0E26', '#161E48', '#283668', '#4C5E90', '#8A9ABC', '#DCE2EA']),
    'nc_wardfloor': pk.make_ramp(['#38505E', '#6A8690', '#9CB4B6', '#C6D4CC', '#E6EAE0', '#FEFCF4']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'nc_cranegrey': pk.make_ramp(['#1C2034', '#3E465C', '#686E80', '#9896A0', '#C8C0BE', '#F6EADE']),
    'nc_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'nc_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'nc_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('nc_dunesky', 'nc_jockeysand', 'nc_clinicwall', 'nc_tankblue',)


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
UP = {True: 7, False: 0}
LIFT = [0]
MID = 31                                                                      # the column of the turtle's back bone; the woman is the mirrored place of the man about it


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included, in the rows of the face."""
    r = YY + LIFT[0]
    return (XX >= x0) & (XX <= x1) & (r >= y0) & (r <= y1)


def at_pose(table, t):
    """What a table of (first pose: state) says at pose t."""
    return table[max(q for q in table if q <= t)]


# ---- the story, pose by pose
HIGH = {0: 0, 1: 1, 2: 2, 3: 3, 16: 2, 17: 1, 18: 0, 23: 1, 25: 0}             # rows between the turtle and the plate
STROKE = {0: 'flat', 4: 'up', 5: 'out', 6: 'down', 7: 'back', 8: 'up', 9: 'out', 10: 'down', 11: 'back', 12: 'up', 13: 'out', 14: 'down', 15: 'out', 18: 'flat', 21: 'lift', 22: 'out', 23: 'push', 25: 'flat'}
NEEDLE = {0: 4, 1: 3, 2: 1, 3: 0, 18: 2, 19: 5, 20: 4, 22: 3, 23: 1, 24: 2, 25: 5, 26: 3, 27: 4}
UPLEFT = {0: 0, 6: 1, 7: 2, 27: 1, 28: 0}
UPRIGHT = {0: 0, 10: 1, 11: 2, 29: 1, 30: 0}


# ---- the room
def wall(T, art):
    r = YY + LIFT[0]
    T.put(XX >= 0, 'nc_tankblue', whole(np.interp(YY if not art else YY + 6, (0, 12, 25, 31), (.2, .5, 1.0, 1.4)), 4))
    T.put(r >= 28, 'nc_clinicwall', whole(np.interp(r, (28, 40), (5.6, 5.0)), 4))
    T.put(r == 28, 'nc_clinicwall', 7.0)
    T.put(r >= 41, 'nc_wardfloor', whole(np.interp(r, (41, 72), (3.6, 5.2)), 4))


def window(T):
    """The art version's wide window over the tanks: sea, a dune and its grass in plain daylight."""
    r = YY + LIFT[0]
    T.put(box(9, 10, 54, 23), 'nc_clinicwall', 7.4)
    T.put(box(10, 11, 53, 22), 'nc_dunesky', whole(np.interp(r, (11, 18), (4.4, 6.2)), 4))
    T.put(box(10, 18, 53, 22), 'nc_soundwater', whole(np.interp(r, (18, 22), (3.4, 4.8)), 2))
    top = 21.5 - 2.6 * np.exp(-((XX - 47) / 8) ** 2) - 1.6 * np.exp(-((XX - 16) / 7) ** 2)
    T.put(box(10, 18, 53, 22) & (r >= top), 'nc_jockeysand', 5.0)
    for x, y, h in ((42, 19, 3), (44, 18, 3), (47, 18, 4), (49, 18, 2), (51, 19, 3), (14, 20, 3), (17, 20, 2)):     # beach grass, all bent by one wind
        for k in range(h):
            T.dot(x + (k == h - 1), y - k, 'nc_duneoats', 3.0 + k * .6)
    T.put(box(9, 23, 54, 23), 'nc_clinicwall', 8.0)
    T.put(box(9, 24, 54, 24), 'nc_tankblue', .4)


def tank(T, cx, y, a, b, deep):
    """A round tub seen from slightly above: rim, water a step lighter, a wall that is darker to the right."""
    r = YY + LIFT[0]
    side = (np.abs(XX - cx) <= a) & (r >= y) & (r <= y + deep + b * np.sqrt(np.clip(1 - ((XX - cx) / a) ** 2, 0, 1)))
    T.put(side, 'nc_tankblue', whole(3.4 - 1.2 * (XX - cx) / a, 2))
    e = ((XX - cx) / a) ** 2 + ((r - y) / b) ** 2
    T.put(e <= 1.05, 'nc_tankblue', 7.6)
    e = ((XX - cx) / (a - 1.4)) ** 2 + ((r - y) / (b - .9)) ** 2
    T.put(e <= 1.0, 'nc_tankblue', whole(5.6 - .3 * (r - y), 2))
    T.put((e <= 1.0) & (r < y - b + 2.1), 'nc_tankblue', 4.0)


PEEK = {1: ['..MMMM..', '.MMLMMM.', 'wMEMMLMw', '........'],
        2: ['..MMMM..', '.MMLMMM.', 'MMEMMLMM', 'HKKMMMMM', '.CCCMMMM', '.wwMMMM.']}
SKIN = dict(M=('nc_loggerhead', 4.0), L=('nc_loggerhead', 5.0), D=('nc_loggerhead', 2.5), K=('nc_loggerhead', 2.5), E=('nc_hair', 0), H=('nc_turtleskin', 4.0), C=('nc_turtleskin', 6.0))


def peek(T, x, foot, how, flip):
    """A turtle's head that comes straight up for its breath and stands in a little light water; going under, the crown with the eye is the last to go."""
    if how:
        T.sprite([row[::-1] if flip else row for row in PEEK[how]], x, foot, dict(SKIN, w=('nc_tankblue', 8.4)))


# ---- the scale
NEEDLES = (((-1, 0), (-2, 0), (-3, 0), (-4, 0)), ((-1, -1), (-2, -1), (-3, -2), (-4, -2)), ((-1, -1), (-1, -2), (-2, -3), (-2, -4)), ((0, -1), (0, -2), (0, -3), (0, -4)),
           ((1, -1), (1, -2), (2, -3), (2, -4)), ((1, -1), (2, -1), (3, -2), (4, -2)))   # the pivot in the middle of the flat side; from rest at the far left, over the top, to a little past the weight
PLATE, PIVOT = 54, 62


def scale(T, t):
    r = YY + LIFT[0]
    T.put(box(15, 64, 47, 65), 'nc_wardfloor', 3.0)
    for y in range(PLATE + 2, 65):
        w = 9 + (y - PLATE) // 4
        T.put(box(MID - w, y, MID + w, y), 'nc_steel', 5.6)
        T.put(box(MID + w - 2, y, MID + w, y), 'nc_steel', 4.4)
        T.put(box(MID - w, y, MID - w, y), 'nc_steel', 7.0)
    T.put(box(17, PLATE, 45, PLATE), 'nc_steel', 8.0)
    T.put(box(17, PLATE + 1, 45, PLATE + 1), 'nc_steel', 4.6)
    d = np.hypot(XX - MID, r - PIVOT)
    top = r <= PIVOT                                                          # a half round: the flat side lies below
    T.put((d <= 7.3) & top, 'nc_steel', 2.4)
    T.put((d <= 6.4) & top, 'nc_scaleband', 5.6)
    T.put((d <= 5.2) & top, 'nc_clinicwall', 8.6)
    T.put(box(MID - 7, PIVOT + 1, MID + 7, PIVOT + 1), 'nc_steel', 2.4)
    for x, y in ((-5, -3), (5, -3)):
        T.dot(MID + x, PIVOT + y, 'nc_steel', 1.6)
    for x, y in NEEDLES[at_pose(NEEDLE, t)] + ((0, 0),):
        T.dot(MID + x, PIVOT + y, 'nc_steel', .6)

# ---- the turtle
SHELL = ['.........rrrrr.........',
         '.....rrrCdPPPdCrrr.....',
         '...rrPPPdPPPPPdPPPrr...',
         '..rPPPPPddPPPddPPPPPr..',
         '.rAAPPdPPdddddPPdPPAAr.',
         'rrAAAdPPPdAAAdPPPdAAArr',
         'rPAAdPPPPdAAAdPPPPdAAPr',
         'rrPPdPPPddPPPddPPPdPPrr',
         '.rrrdCCCdPCCCPdCCCdrrr.',
         '...rrrrrdCCCCCdrrrrr...',
         '.......rrrRRRrrr.......']
FACE = ['..sssssssss.',
        '.ssnnnnnnnss',
        '.snnMMMMMnns',
        '.nMMLMMLMMMn',
        '.MDDMLMMMLMM',
        '.MMeEMMLMMMM',
        'MMMEEMMMMLMM',
        'HMMMMMMMMMMM',
        'HHKKKKKMMMMM',
        '.HCCCCCCCMM.',
        '...CCCCCCC..']
# root, middle and tip of the left front flipper, from the shell's first column and its lowest row; AHEAD: by how much the right one leads
FLIP = {'up': ((4, 0), (-1, .5), (-5, -4.5)), 'out': ((4, -1), (0, 3), (-4, 6)), 'down': ((5, 0), (2, 6), (0, 11)), 'back': ((5, 0), (4, 5), (6, 9)),
        'flat': ((4, 0), (0, 4), (-4, 5)), 'lift': ((4, 0), (0, 3), (-4, 3)), 'push': ((4, 0), (0, 3), (-4, 6))}
AHEAD = {'up': (0, 1), 'out': (1, 1), 'down': (1, -1), 'back': (-1, -1), 'lift': (0, 1)}


def flipper(T, way, x0, foot, flip):
    r = YY + LIFT[0]
    lead = AHEAD.get(way, (0, 0)) if flip else (0, 0)
    P = [np.array((x0 + p[0] + k * lead[0], foot + p[1] + k * lead[1]), float) for k, p in zip((0, .5, 1), FLIP[way])]
    if flip:
        P = [np.array((2 * MID - p[0], p[1])) for p in P]
    best, edge = np.full((N, N), 99.0), np.zeros((N, N))
    for k in np.linspace(0, 1, 40):
        c = (1 - k) ** 2 * P[0] + 2 * k * (1 - k) * (2 * P[1] - (P[0] + P[2]) / 2) + k * k * P[2]
        w = np.interp(k, (0, .35, .7, 1), (2.0, 2.5, 1.9, .8) if way != 'up' else (1.8, 1.7, 1.6, .7))
        d = np.hypot(XX - c[0], r - c[1]) - w
        near = d < best
        edge = np.where(near, r - c[1], edge)
        edge = np.where(near & (k < .3), 0, edge)                               # no pale rim at the root, beside the head
        best = np.minimum(best, d)
    T.put(best <= .25, 'nc_loggerhead', 3.4)
    T.put((best <= .25) & (best > -.75), 'nc_loggerhead', 5.4)
    T.put((best <= .25) & (best > -.75) & (edge > 0), 'nc_turtleskin', 5.0)
    if way == 'up':                                                           # raised, it shows its pale underside
        T.put(best <= -.5, 'nc_turtleskin', 5.8)


def over(T, S, on):
    """Lay what S holds inside the mask `on` over T."""
    for i, name in enumerate(S.names):
        T.put(on & (S.name == i), name, S.step)


def head_of(t):
    """The head by itself, a sheet of its own."""
    high = at_pose(HIGH, t)
    face = list(FACE)
    if 19 <= t <= 20 or t >= 28:                                              # the lid comes down: skin, and one dark line
        face[5], face[6] = face[5].replace('eE', 'MM'), face[6].replace('EE', 'DD')
        face[4] = face[4].replace('DD', 'MM')
    H = Tones()
    H.sprite(face, MID - 5, 54 - high + (high > 0), dict(SKIN, e=('nc_railshine', 6.0), n=('nc_turtleskin', 2.4), s=('nc_loggerhead', 1.0)))
    return H


def turtle(T, t):
    high, way = at_pose(HIGH, t), at_pose(STROKE, t)
    x0, foot = MID - 11, 49 - high                                              # the shell's first column and its lowest row
    T.sprite(SHELL, x0, foot, dict(r=('nc_loggerhead', 6.2), R=('nc_loggerhead', 7.0), d=('nc_loggerhead', 1.6), A=('nc_loggerhead', 5.0), P=('nc_loggerhead', 4.2), C=('nc_loggerhead', 3.4)))
    H = head_of(t)
    head = H.step >= 0
    if way != 'up':
        S = Tones()
        for f in (False, True):
            flipper(S, way, x0, foot, f)
        beside = sum(np.roll(head, (dy, dx), (0, 1)) for dx in (-2, -1, 1, 2) for dy in (-1, 0, 1)) > 0
        S.step[beside & (S.step >= 0)] = 2.5                                  # the head's shadow on the flippers
        S.name[beside & (S.step >= 0)] = S.index('nc_loggerhead')
        gap = sum(np.roll(head, (dy, -1), (0, 1)) for dy in (-1, 0, 1)) > 0       # one clear column before the beak
        over(T, S, ~(gap & (YY + LIFT[0] > foot) & (XX < MID)) if way in ('out', 'flat', 'lift', 'push') else S.step >= 0)
    else:
        T.put(box(MID - 9, foot, MID + 9, foot + 2), 'nc_loggerhead', 2.5)       # the shoulders in the shell's shadow
    over(T, H, head)


# ---- people: two bones to an arm and to a leg, each of one length
def joint(a, c, bone, side):
    """The joint between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def bone_line(T, a, b, wide, ramp, tone, dark):
    """A line as thick as `wide`, its lower or left edge darker."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = max(1e-6, float(np.hypot(dx, dy)))
    r = YY + LIFT[0]
    k = np.clip(((XX - a[0]) * dx + (r - a[1]) * dy) / n ** 2, 0, 1)
    ox, oy = XX - a[0] - k * dx, r - a[1] - k * dy
    d = np.hypot(ox, oy)
    T.put(d <= wide / 2, ramp, tone)
    T.put((d <= wide / 2) & (oy * .8 - ox * .5 > wide / 2 - 1.0), ramp, dark)


BONE, SHIN = 4.7, 4.9
ARMS = []
FACES = {'he': {0: 'down', 3: 'look', 12: 'smile', 15: 'down', 22: 'look', 25: 'smile', 30: 'look'}, 'she': {0: 'down', 4: 'look', 11: 'smile', 16: 'down', 23: 'look', 26: 'smile', 31: 'look'}}
WHO = {'he': dict(top=('nc_navyshirt', 3.6), legs=('nc_cranegrey', 5.0), skin='nc_skintan', tone=5.4, hair=('nc_hair', .8), lit=('nc_hair', 2.6)),
       'she': dict(top=('nc_coral', 5.4), legs=('nc_denim', 3.0), skin='nc_skinlight', tone=6.2, hair=('nc_railshine', 8.4), lit=('nc_railshine', 9.4))}
HEADS = {'he': ['.kKkkK..', 'KkkkKss.', 'kkkqses.', '.kksssSn', '..sssss.', '..sssmm.', '..sssss.'],
         'she': ['..kKkk..', '.kKKkss.', 'kkkqses.', 'kkksssSn', '.ksssss.', '..sssmm.', '..sssss.']}
# gloves: the near hand with four fingers over the shell's edge and the thumb under it, the far one with its fingers over the edge behind, and an open hand
HAND = {'near': ['.gGGG', 'GGggg', 'GGGGG', '.tggg'], 'far': ['.GGG', 'GGgg', 'GGGG'], 'open': ['.t..', 'GGGG', 'GGGg', 'gGG.']}


def pose_of(t):
    """How far the two are up (0 low, 3 high), and whether they hold the shell or have let go of it."""
    high = at_pose(HIGH, t) if t < 18 else 0
    return high, not 19 <= t <= 29


def raised(T, t):
    """Flippers at the top of the stroke: like wings, before the sleeves and under the hands, one a little ahead of the other."""
    if at_pose(STROKE, t) == 'up':
        S = Tones()
        for f in (False, True):
            flipper(S, 'up', MID - 11, 49 - at_pose(HIGH, t), f)
        over(T, S, (np.abs(XX - MID) > 7) & (head_of(t).step < 0))


def person(T, who, t, part):
    """One volunteer, drawn on the left and facing right; part: what lies behind the turtle, or before it."""
    W, (high, hold) = WHO[who], pose_of(t)
    top, tone = W['top']
    sh = (10.0 + .1 * (3 - high), 42.5 - high * .8)
    hip = (8.0 - .3 * (3 - high), 51.0 - high * .4)
    rim = 44 - high
    arm = (sh[0], sh[1] + 1)                                                  # the joint of the arm, a row under the collar
    if not hold:
        sh = (sh[0] - .6, sh[1])
        arm = (arm[0] - .6, arm[1])
    near = (16.6, rim) if hold else (12.6, rim + 4)
    far = (18.0, rim - 4) if hold else (14.0, rim - 1)
    if part == 'back':
        a, b = arm, joint(arm, far, BONE, 1)
        ARMS.append((who, 'far', a, b, far))
        bone_line(T, a, b, 2.8, top, tone - 1.2, tone - 1.8)
        bone_line(T, b, far, 2.4, top, tone - 1.2, tone - 1.8)
        for foot, dark in (((11.5, 58.5), 1.0), ((6.5, 58.5), 0)):
            k = joint(hip, foot, SHIN, -1)
            bone_line(T, hip, k, 3.2, W['legs'][0], W['legs'][1] - dark, W['legs'][1] - dark - .8)
            bone_line(T, k, foot, 2.6, W['legs'][0], W['legs'][1] - dark, W['legs'][1] - dark - .8)
            x = int(foot[0])
            T.put(box(x - 1, 59, x + 1, 59), 'nc_hair', 2.0 - .4 * dark)
            T.put(box(x - 1, 60, x + 2, 60), 'nc_hair', 1.2 - .4 * dark)
        for k in np.linspace(0, 1, 12):
            x, y = sh[0] + (hip[0] - sh[0]) * k, sh[1] + (hip[1] - sh[1]) * k
            w = 3.1 - .6 * k
            T.put((np.abs(XX - x + .4) <= w) & (np.abs(YY + LIFT[0] - y) <= .6), top, tone)
            T.put((np.abs(XX - x + .4) <= w) & (XX - x + .4 < -w + 1.0) & (np.abs(YY + LIFT[0] - y) <= .6), top, tone - .9)
        S = (W['skin'], W['tone'])
        how = at_pose(FACES[who], t)
        hx, hy = round(sh[0]) - 3 + (how == 'down'), round(sh[1]) - 2 - (how == 'smile')
        for y in range(hy + 1, round(sh[1])):                                 # the neck
            for x in (3, 4):
                T.dot(round(sh[0]) - 3 + x, y, W['skin'], W['tone'] - .5)
        C = dict(s=S, S=(W['skin'], W['tone'] + .6), n=S, q=(W['skin'], W['tone'] - .5), m=(W['skin'], W['tone'] - 1.0), e=('nc_hair', 0), z=(W['skin'], W['tone'] - 3.0), k=W['hair'], K=W['lit'])
        rows = list(HEADS[who])
        if how == 'smile':                                                    # the head goes back, the eyes shut, and the corner of the mouth goes up
            rows[2], rows[4] = rows[2].replace('e', 'z'), rows[4][:4] + 'm' + rows[4][5:]
        T.sprite(rows, hx, hy, C)
    else:
        cuff(T, far, top, tone)
        if not hold:                                                          # the shirt's fold between the two arms
            T.put(box(11, rim - 1, 14, rim + 1), top, tone - 1.2)
        T.sprite(HAND['far' if hold else 'open'], round(far[0]) + 1, round(far[1]) + (1 if hold else 2), dict(g=('nc_mintglove', 3.4), G=('nc_mintglove', 4.6), t=('nc_mintglove', 2.8)))
        a, b = arm, joint(arm, near, BONE, 1)
        ARMS.append((who, 'near', a, b, near))
        bone_line(T, a, b, 3.2, top, tone + .8, tone - .6)
        bone_line(T, b, near, 2.6, top, tone + .8, tone - .6)
        cuff(T, near, top, tone + 1.8)
        T.sprite(HAND['near' if hold else 'open'], round(near[0]) + 1, round(near[1]) + 2, dict(g=('nc_mintglove', 4.6), G=('nc_mintglove', 6.0), t=('nc_mintglove', 3.8)))


def cuff(T, c, ramp, tone):
    """The end of the sleeve, a step lighter."""
    x, y = round(c[0]), round(c[1])
    for k in (-1, 0, 1):
        T.dot(x, y + k, ramp, tone)


def mirrored(T, paint):
    """Paint on a sheet of its own and lay it over T the other way round about the turtle's back bone."""
    S = Tones()
    paint(S)
    for y, x in zip(*np.nonzero(S.step >= 0)):
        if 0 <= 2 * MID - x < N:
            T.step[y, 2 * MID - x], T.name[y, 2 * MID - x] = S.step[y, x], T.index(S.names[S.name[y, x]])


def scene(p, art):
    t = (p + START) % BEATS
    LIFT[0] = UP[art]
    ARMS.clear()
    T = Tones()
    wall(T, art)
    if art:
        window(T)
    tank(T, 14, 34, 14, 3.8, 7)
    tank(T, 48, 34, 14, 3.8, 7)
    peek(T, 18, 36, at_pose(UPLEFT, t), True)
    peek(T, 37, 36, at_pose(UPRIGHT, t), False)
    scale(T, t)
    if art:                                                                   # a bucket waits on the wet floor
        T.sprite(['..hhhhh..', '.h.....h.', 'wwwwwwwww', '.bbbbbBd.', '.bbbbbBd.', '..bbbbd..', '..bbbbd..'], 50, 69, dict(h=('nc_steel', 4.0), w=('nc_tankblue', 7.0), b=('nc_tankblue', 4.4), B=('nc_tankblue', 5.4), d=('nc_tankblue', 3.0)))
    person(T, 'he', t, 'back')
    mirrored(T, lambda S: person(S, 'she', t, 'back'))
    turtle(T, t)
    person(T, 'he', t, 'front')
    mirrored(T, lambda S: person(S, 'she', t, 'front'))
    raised(T, t)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


START = 13                                                                    # the pose of the story that opens the film


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'weighing day')


if __name__ == '__main__':
    walls = {'the wall': [(y, pk.shade('nc_tankblue', s)) for y, s in ((0, .2), (12, .5), (25, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
