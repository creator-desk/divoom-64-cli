"""skyline-pinch: a boy on a high dune in Indiana shuts one eye and holds the whole far skyline of Chicago on the flat of one hand, for the Indiana series, 16 May 2028, on a 64x64 LED panel.

The picture. Sunset from the top of a dune at the south end of Lake Michigan. The sun has nearly half gone down in the lake, and in front of it stands the city, a dark row of teeth two to five rows high. A boy of eight in a teal jumper with quiet stripes holds out one hand and has one eye shut. The hand is an open palm turned up, seen from the side: flat, stretched away from him, a line of shade beneath it, the thumb a small nub at the end nearer his face, the wrist coming up under the heel; it is seen only while it touches the city. It has the tones of his face. His father stands behind him in a brick red coat. Marram grass blows on the crest.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). It opens in the middle, with the city up: the boy smiles, and his father, one eye shut, has bent his knees and leaned forward until his eyes are on the row of the boy's eyes, and there it is for him too. The city goes back down to the lake and stands a hair crooked, its left half a row too low, the hand still under it; the boy opens both eyes, the father straightens up, and the hand lifts the low side level. A low cloud with three humps, wider than the sun and less high, drifts by in front of it from right to left; the top of the disc stays in sight above it, and for as long as the light is dim the first windows are lit, on the lake and on his hand at once. As the cloud moves off he lets go: the arm reaches down past the dune, its hand below the picture, and hangs at his side. Then he shuts one eye again, the arm comes up the same way, the palm is under the city's foot, and the city goes up with it, four rows clear of the lake; the horizon shows empty on both sides of the hand, and the mirror in the water sinks as far as the city has risen. City and palm tip together, the far end a row lower, then the near end; he holds his breath, and they steady.

How the loop closes. The sun stands at the same height from the first frame to the last; what comes and goes is the cloud. In the last frame the city stands steady on the palm and the father has just come down beside the boy, and the first goes on from there.

The face. The light text pair stands on the plum top of the sunset. The horizon is on row 43, so that hand, heads and city all stay below the date, placed to the horizon just as in the art version; the city at its highest reaches row 35, the sun row 29. The art version has the horizon seven rows higher, three thin bars of cloud, and more of the dune, the jumper and the grass.

Facts, each from a page or a form that was read, or worked out as said. Indiana Department of Natural Resources, Indiana Dunes State Park: dunes that tower nearly 200 feet above Lake Michigan, more than three miles of beach. National Park Service, Indiana Dunes: Mount Baldy 120 feet; marram grass keeps its leaves above the rising sand of the foredune. Indiana Dunes Tourism: the skyline of Chicago can be seen on clear days. Worked out from the coordinates of the park and of the middle of Chicago: 54 km, on a bearing of 298 degrees. Worked out with the usual formula for the sun's declination: on 16 May the sun sets there on a bearing of 297 degrees, so it goes down behind the towers. Worked out with ordinary refraction: from an eye 58 m above the lake about the lowest 45 m of the city are below the horizon, from the beach about 170 m. United States Department of Agriculture, plant guide for American beachgrass: 1 to 4.9 feet tall, many stems to a clump, narrow leaves up to 31.5 inches long. University of Michigan for the Consumer Product Safety Commission, 1977, body sizes of children: a boy of eight has a head 19.1 cm high, 15.7 cm from chin to hairline.

Sizes. The boy's head is 18 rows with its hair and 17 columns wide; his open hand is 16 columns long and 7 rows high with the thumb, about as long as his face is high, and carries a city 12 columns wide. The father's head is 14 rows: he stands a good step farther back. A tower of 400 m at 54 km is 0.4 degrees high and the sun is half a degree across, so a tower five rows high belongs to a sun of about six; this sun is 26 across, four times too large, so that the whole city stands inside it.

Where it departs from them. The boy is turned toward us by more than a boy who looks at the lake would be, so that both eyes are seen, one open and one shut. The city is made of blocks of our own and copies no tower. The windows would come on later than this.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'skyline-pinch'
FRAMES, SPEED = 48, 200
META = {"title": "In One Hand", "category": "nature",
        "description": "Sunset from a high dune at the Indiana Dunes, marram grass blowing. Fifty kilometres off across Lake Michigan stand the towers of Chicago, no bigger than teeth, and the sun goes down right behind them. A boy shuts one eye, brings one open hand up under the skyline and holds the whole city on the flat of it, clear of the lake. It tips, he holds his breath, and it stands still. His father bends down until his eye is where the boy's eye is, and is impressed. Then the city goes back, a hair crooked, and the flat of the hand sets it straight. "
                       "#indiana #dunes #chicago #sunset #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_coppersunset': pk.make_ramp(['#2A2848', '#6A4468', '#B85E6C', '#EA8658', '#FFC078', '#FFF2CC']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'in_duneoats': pk.make_ramp(['#2E3E30', '#566634', '#889044', '#BCB864', '#E6DC9C', '#FBF8DA']),
    'in_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'in_dune': pk.make_ramp(['#5A4468', '#94727E', '#C8A08A', '#E6C69C', '#F8E4BC', '#FFF8E4']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'in_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('in_coppersunset',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan: HZ is the last row of sky; everything near stands from it, so that the boy's open eye is on the horizon's row
HZ = {False: 43, True: 36}
SUN = (46, -2, 13)                                                            # the sun's disc: column, rows of its middle below the waterline, half width
DISC = 8.7                                                                    # its colour, paler than the boy's skin
BODY, RIM = 2.8, 6.8                                                          # the cloud: dusky plum, its top edge lit
CITY_X = 39

# ---- what happens, pose by pose (32 poses); the loop opens at pose START, with the city up on the hand
START = 14
LIFT = {0: 0, 4: 1, 5: 2, 6: 3, 7: 4, 17: 3, 18: 2, 19: 1, 20: 0}              # rows between the city's foot and the lake
TIP = {0: 0, 8: 1, 10: -1, 12: 0, 20: -1, 24: 0}                               # which half stands a row lower: 1 the right, -1 the left; a palm that carries the city tips with it
#       the arm: its flat hand under the city's foot and touching it, or on its way with the hand below the picture, or hanging
ARM = {0: 'hangs', 2: 'on its way', 3: 'holds', 29: 'on its way', 30: 'hangs'}
BOY = {0: 'shut', 12: 'glad', 17: 'shut', 21: 'both', 25: 'glad2', 30: 'both'}
#       the father: eyes and mouth, rows he has bent, columns he leans forward; he is up again before the cloud comes
DAD = {0: ('look', 0, 0), 11: ('shut', 0, 0), 12: ('shut', 3, 1), 13: ('shut', 6, 2), 15: ('glad', 6, 2), 19: ('look', 3, 1), 21: ('look', 0, 0)}
#       the cloud's first column; it moves four columns after a pose of one frame and eight after one of two, and never leaves a sliver of the sun
CLOUD = {0: -12, 1: -16, 2: None, 20: 62, 21: 58, 22: 50, 23: 46, 24: 38, 25: 32, 26: 24, 27: 20, 28: 12, 29: 8, 30: 0, 31: -4}
#       the rows of its top and its foot above the lake, column by column: three unlike humps with steep round shoulders, wider than the sun and lower
TOPS = (5, 6, 7, 8, 8, 8, 8, 7, 7, 9, 10, 11, 11, 11, 11, 11, 11, 11, 10, 9, 8, 8, 9, 10, 10, 10, 10, 10, 9, 8, 7, 7, 7, 7, 7, 6, 6, 6, 5, 4)
FEET = (4, 4, 3, 3, 3, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4)
LAMPS = {0: 0, 24: 1, 25: 3, 27: 5, 28: 3, 29: 1, 30: 0}

SKY = {False: ((0, .2), (12, .8), (25, 1.5), (31, 3.2), (37, 4.8), (43, 6.2)), True: ((0, 1.2), (10, 2.0), (20, 3.4), (29, 5.0), (36, 6.4))}


def sky(T, p, art):
    h = HZ[art]
    T.put(YY <= h, 'in_coppersunset', whole(np.interp(YY, *zip(*SKY[art])), 4))
    d = np.hypot(XX + .5 - SUN[0], YY + .5 - h - 1 - SUN[1])
    T.lift((YY <= h) & (d < SUN[2] + 4), .5)
    T.put((YY <= h) & (d < SUN[2]), 'in_coppersunset', DISC)
    if art:                                                                  # three thin bars of cloud lit from below
        for y, a, b in ((9, 27, 52), (10, 33, 60), (15, 4, 22), (16, 9, 27), (20, 40, 61)):
            T.lift((YY == y) & (XX >= a) & (XX <= b), 1.0)
    at = at_pose(CLOUD, p)
    dim = at_pose(LAMPS, p) >= 2
    if at is not None:
        for i, (top, foot) in enumerate(zip(TOPS, FEET)):
            on, up = XX == at + i, h - YY
            T.put(on & (up <= top) & (up >= foot), 'in_coppersunset', BODY)
            T.put(on & (up < foot) & (T.step == DISC) & dim, 'in_coppersunset', 7.0)        # the sun's foot glows through the haze below, so that the windows show
            T.put(on & (up < top) & (up >= top - 2) & (up > foot), 'in_coppersunset', BODY + .7)
            T.put(on & (up == foot) & (top > foot + 1), 'in_coppersunset', BODY - .6)
            T.put(on & (up == top), 'in_coppersunset', RIM)


def lake(T, p, art):
    h = HZ[art]
    T.put(YY > h, 'in_coppersunset', whole(np.interp(YY, (h + 1, h + 4, h + 12), (3.6, 2.6, 1.8)), 2))
    T.put(YY == h + 1, 'in_coppersunset', 5.0)
    dim = at_pose(LAMPS, p) >= 2
    T.water, T.path = T.step.copy(), np.zeros((N, N), bool)
    # the sun's path: level dashes of unlike length, each row with its own slow step
    for j, (row, bits) in enumerate(((2, ((39, 45), (48, 58))), (3, ((42, 52), (55, 57))), (4, ((40, 41), (44, 55))), (5, ((43, 48), (51, 53))), (6, ((45, 53),)), (7, ((44, 46), (49, 51))), (8, ((46, 50),)))):
        s = (p // 4 + j) % 4 in (1, 2)
        for a, b in bits:
            on = (YY == h + row) & (XX >= a + s) & (XX <= b + s)
            T.put(on, 'in_coppersunset', (4.8 if dim else 5.8) - .2 * j)
            T.path |= on


# ---- the city: twelve columns of unlike blocks, no known tower among them
TOWERS = (2, 3, 2, 4, 2, 3, 5, 3, 2, 4, 4, 2)
PANES = ((10, 1), (6, 2), (8, 0), (3, 1), (1, 0))                                # lit windows: tower, row above its foot


def city(T, p, art):
    h, up = HZ[art], at_pose(LIFT, p)
    for i, n in enumerate(TOWERS):
        tilt = -(i >= 7) if at_pose(TIP, p) > 0 else -(i <= 4) if at_pose(TIP, p) < 0 else 0
        for j in range(n):
            T.dot(CITY_X + i, h - up - tilt - j, 'in_coppersunset', .6)
        for k in range(n):                                                   # the mirror hangs as far below the waterline as the foot stands above it
            if k:
                T.dot(CITY_X + i, h + 1 + up + k, 'in_coppersunset', 1.4 + .3 * k)
    for i, j in PANES[:at_pose(LAMPS, p)]:
        T.dot(CITY_X + i, h - up - j, 'in_coppersunset', 8.4)


# ---- limbs as strips of a given half width
def strip(pts, r0, r1):
    """The mask of a bent strip through the points, its half width going from r0 to r1."""
    best = np.full((N, N), 99.0)
    for i, ((ax, ay), (bx, by)) in enumerate(zip(pts, pts[1:])):
        vx, vy = bx - ax, by - ay
        t = np.clip(((XX + .5 - ax) * vx + (YY + .5 - ay) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
        best = np.minimum(best, np.hypot(XX + .5 - ax - vx * t, YY + .5 - ay - vy * t) - r0 - (r1 - r0) * (i + t) / (len(pts) - 1))
    return best <= 0


# the hand: an open palm turned up, seen from the side, its thumb a nub at the end nearer his face, the wrist under the heel
SKIN = {'S': ('in_skinolive', 5.0), 's': ('in_skinolive', 4.2)}
PALM = ['S...............', 'SS..............', 'SSSSSSSSSSSSSS..', '.SSSSSSsSSSSSSSS', '.sSSSSSSsssssss.', '..sSSSSs........', '...sSSs.........']
STRIPE = 4.5                                 # the sleeve's lighter stripe, quieter than the chest's
UPPER, FORE = 13.2, 11.8


def bone(p, q, r0, r1):
    """A straight limb from p to q, its half width going from r0 to r1, without ends; and how far along it each pixel lies."""
    n = np.hypot(q[0] - p[0], q[1] - p[1])
    ux, uy = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    x, y = XX + .5 - p[0], YY + .5 - p[1]
    t = x * ux + y * uy
    return np.abs(x * uy - y * ux) <= r0 + (r1 - r0) * np.clip(t / n, 0, 1), t


def elbow(s, w, upper=UPPER, fore=FORE):
    """The elbow, below the line from shoulder to wrist, or behind it when the arm hangs; both bones keep their length or the build stops."""
    d = np.hypot(w[0] - s[0], w[1] - s[1])
    if not abs(upper - fore) < d < upper + fore:
        raise ValueError(f'wrist {w} out of reach: {d:.1f}')
    a = (d * d + upper ** 2 - fore ** 2) / (2 * d)
    b = np.sqrt(upper ** 2 - a * a)
    return s[0] + a * (w[0] - s[0]) / d - b * (w[1] - s[1]) / d, s[1] + a * (w[1] - s[1]) / d + b * (w[0] - s[0]) / d


def arm(T, p, art):
    h = HZ[art]
    does, up, tip = at_pose(ARM, p), at_pose(LIFT, p), at_pose(TIP, p)
    holds, hangs = does == 'holds', does == 'hangs'
    x, top = CITY_X - 2, h + 1 - up                                          # the palm: its first column, the thumb's, and its top row
    left, right = tip < 0, tip > 0                                           # the end that is a row lower, with the wrist when it is the left
    s = (26.8 if hangs else 23.5, h + 13.2)                                   # a hanging arm starts at the side of the body
    if holds:
        wx, wy = x + 4.9, top + 5.2 + left
    else:                                                                    # both wrists lie below the panel's edge
        wx, wy = (s[0] + 9, s[1] + 23) if hangs else (s[0] + 16, s[1] + 17.8)
    e = elbow(s, (wx, wy))
    upper, a = bone(s, e, 2.9, 2.4)
    fore, b = bone(e, (wx, wy), 2.6, 1.6)
    # the two meet in a mitre, so that the elbow is a corner; the stripes run square across each bone
    u, v = np.subtract(e, s) / UPPER, np.subtract((wx, wy), e) / FORE
    past = (XX + .5 - e[0]) * (u + v)[0] + (YY + .5 - e[1]) * (u + v)[1] > 0
    upper, fore = (upper & ~past & (a > 0)) | strip((s, s), 2.9, 2.9), fore & past & (b < FORE)
    sleeve = upper | fore
    around = sum(np.roll(sleeve, d, ax).astype(int) for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
    sleeve = (sleeve & (around > 1)) | (around > 2)                            # no single pixel out of the elbow, none missing in its crook
    along = np.where(fore, b, UPPER - a)                                      # both counted from the elbow
    edge = np.zeros_like(sleeve)
    edge[:, 1:] |= sleeve[:, :-1]
    edge[:, :-1] |= sleeve[:, 1:]
    edge[1:] |= sleeve[:-1]
    edge[:-1] |= sleeve[1:]
    T.put(edge & ~sleeve & (XX < (s[0] if hangs else 28)) & (YY > h + (11 if hangs else 9)) & (YY < h + 25), 'in_cloth_teal', 1.6)
    # hanging, it has the chest's own level stripes, one row lower
    T.put(sleeve, 'in_cloth_teal', np.where((YY - h - 1) // 2 % 2 == 0, 5.2, 4.0) if hangs else np.where(np.floor(along / 2) % 2 == 0, STRIPE, 4.0))
    under = np.roll(sleeve, 1, 0) & ~sleeve & ~T.sand & np.roll(T.sand, -1, 0) & (XX > 28) & (XX < 35)
    T.put(under, 'in_dune', 6.4)                                              # no single dark pixel of lake between the sleeve and the crest
    hand = np.zeros((N, N), bool)
    if holds:
        for a, b, low in ((0, 7, left), (7, 9, False), (9, 16, right)):
            hand |= T.sprite(['.' * a + row[a:b] for row in PALM], x, top + 4 + low, SKIN)
        if right:
            hand |= T.sprite(['s'], x + 8, top + 3, SKIN)                     # closes the step under a palm whose far end is down
    return s, e, (wx, wy), hand | sleeve


# ---- the boy of eight, three quarters from the front: 17 columns, 18 rows of head
KID = {'h': ('in_hair', 3.4), 'H': ('in_hair', 2.4), 'g': ('in_hair', 4.6), 's': ('in_skinolive', 5.0), 'l': ('in_skinolive', 6.4), 'S': ('in_skinolive', 4.2), 'e': ('in_hair', .6), 'b': ('in_hair', 2.6), 'm': ('in_skinolive', 3.0), 'n': ('in_skinolive', 3.4),
       'c': ('in_skinolive', 4.4), 'w': ('in_hair', 9.6), 't': ('in_cloth_teal', 5.4), 'T': ('in_cloth_teal', 3.8)}
KIDTOP = ['.....hhhhhh......', '...hhhhhhhhhh....', '..hhhhggghhhhhh..', '.hhhgggghhhhhhhh.', '.hhhhhhhhhhhhhhh.', 'hhhhhhhhhhhhshhh.', 'hhhhhhhhhhsssshs.']
KIDFACE = {'shut': ['HhhhhhhssssssssS.', 'Hhhhhhsbbbssssbb.', 'Hhhhhhssssssswes.', 'HhhSsseeessssees.'],
           'both': ['HhhhhhhsbbsssbbS.', 'Hhhhhhssssssssss.', 'Hhhhhhsswessswes.', 'HhhSsssseesssees.']}
KIDLOW = {'calm': ['HhSSssssssssssll.', '.HSssssssssssslll', '.HhssssssssssslS.', '..HssssssssmmmSs.', '...SssssssssssSs.', '....SsssssssssS..', '.....SSssssssS...', '......SSSSSS.....', '.......nnnn......'],
          'glad': ['HhSSssssssssssll.', '.HSssssssssssslll', '.HhsssccsssssslS.', '..HssssssmsssmSs.', '...SssssssmmmsSs.', '....SsssssssssS..', '.....SSssssssS...', '......SSSSSS.....', '.......nnnn......']}
KIDS = {'shut': ('shut', 'calm'), 'glad': ('shut', 'glad'), 'both': ('both', 'calm'), 'glad2': ('both', 'glad')}


def boy(T, p, art):
    h = HZ[art]
    x, top = 13, h - 10
    body = (YY >= h + 10) & (np.abs(XX - 20.5) <= np.interp(YY, (h + 10, h + 11, h + 13, h + 16), (3.5, 6, 8, 8.6)))
    T.put(body, 'in_cloth_teal', np.where((YY - h) // 2 % 2 == 0, 5.2, 4.0))
    eyes, mouth = KIDS[at_pose(BOY, p)]
    T.sprite(KIDTOP + KIDFACE[eyes] + KIDLOW[mouth], x, top + 19, KID)


# ---- the father behind him, turned the same way
COAT = ('in_cloth_rust', 3.0)
MAN = {'h': ('in_hair', .8), 'H': ('in_hair', 1.8), 's': ('in_skinolive', 4.8), 'l': ('in_skinolive', 6.0), 'S': ('in_skinolive', 4.0), 'e': ('in_hair', .2), 'b': ('in_hair', 2.4), 'm': ('in_skinolive', 3.2),
       'n': ('in_skinolive', 3.2), 'k': (COAT[0], COAT[1] + 1.6)}
MANTOP = ['..hhhhh....', '.hhHHhhhh..', 'hhHhhhhhhh.', 'hhhhhhhhhh.', 'hhhhhsssss.']
MANEYE = {'look': ['hhhsbbssbb.', 'hhssssssss.', 'hSsssessel.', 'hSsssessel.'], 'shut': ['hhhsssssbb.', 'hhsbbbssss.', 'hSssssssel.', 'hSsseeesel.']}
MANLOW = {'calm': ['.Sssssssll.', '.ssssssss..', '..ssssmms..', '..Sssssss..', '...SSSSS...', '...nnnn....', '..kkkkkk...'], 'glad': ['.Sssssssll.', '.sssmsssm..', '..sssmmms..', '..Sssssss..', '...SSSSS...', '...nnnn....', '..kkkkkk...']}
MEN = {'look': ('look', 'calm'), 'shut': ('shut', 'calm'), 'glad': ('shut', 'glad')}


def father(T, p, art):
    h = HZ[art]
    look, down, lean = at_pose(DAD, p)
    top = h - 14 + down
    y = YY - top - 1
    x = XX - lean * np.clip(1.6 - y / 24, 0, 1)                              # the coat follows the head, less and less toward the hem
    cloth, tone = COAT
    T.put((y >= 14) & (x <= np.interp(y, (14, 15, 17, 20), (7, 8.4, 9.6, 10))) & ((lean == 0) | (x >= np.interp(y, (14, 15, 17), (2, .8, 0)))), cloth, tone)
    T.put((y >= 15) & (x >= 6.5) & (x < 8.5), cloth, tone - .6)
    # the near arm: shoulder, elbow behind, hand in the jacket's pocket
    a, c = (3.6 + lean, top + 18.5), (7.4 + .5 * lean, top + 34)
    b = elbow(a, c, 9.6, 7.9)
    sleeve = strip((a, b), 2.3, 2.2) | strip((b, c), 2.2, 1.8)
    edge = np.zeros_like(sleeve)
    edge[:, 1:] |= sleeve[:, :-1]
    edge[1:] |= sleeve[:-1]
    T.put(edge & ~sleeve & (y > 16), cloth, tone - 1.6)
    T.put(sleeve, cloth, tone + .5)
    eyes, mouth = MEN[look]
    T.sprite(MANTOP + MANEYE[eyes] + MANLOW[mouth], lean, top + 15, MAN)


# ---- the dune and its marram grass
def dune(T, p, art):
    h = HZ[art]
    crest = np.interp(XX, (0, 14, 30, 46, 63), (h + 15, h + 14, h + 15.5, h + 12.5, h + 9))
    T.sand = YY >= crest
    T.put(T.sand, 'in_dune', whole(np.clip(4.6 - .16 * (YY - crest), 2, 6), 2))
    T.put((YY >= crest) & (YY < crest + 1), 'in_dune', 6.4)


CLUMPS = {False: ((58, 62, 12), (46, 64, 8)), True: ((60, 58, 15), (50, 61, 11), (42, 64, 9), (4, 64, 10))}


def marram(T, p, art):
    gust = np.sin(2 * np.pi * p / BEATS * 2)
    for cx, foot, size in CLUMPS[art]:
        for i in range(9):
            lean = (i - 4) * .9 - 1.6 - 1.4 * gust
            tall = size * (1 - .06 * abs(i - 4)) - (i * 5 % 4)
            for t in np.linspace(0, 1, 2 * size):
                x = cx + (i - 4) * .5 + lean * t * t * 1.6
                y = foot - tall * (t - .28 * t ** 3 * abs(lean) / 3)
                T.dot(x, y, 'in_duneoats', (1.8 if i % 3 == 0 else 3.0) + 2.4 * t)


def crumbs(T, arm):
    """Scraps of the sun's path, up to three pixels, left beside the hand and the sleeve go back to plain water. `arm`: the mask of both."""
    left = {(y, x) for y, x in zip(*np.nonzero(T.path & ~arm))}
    drawn = np.pad(arm, 1)
    while left:
        patch, todo = [], [left.pop()]
        while todo:
            y, x = todo.pop()
            patch.append((y, x))
            near = {(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)} & left
            left -= near
            todo += near
        if len(patch) <= 3 and any(drawn[y:y + 3, x:x + 3].any() for y, x in patch):
            for y, x in patch:
                T.dot(x, y, 'in_coppersunset', T.water[y, x])


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    sky(T, p, art)
    lake(T, p, art)
    city(T, p, art)
    dune(T, p, art)
    father(T, p, art)
    boy(T, p, art)
    marram(T, p, art)
    crumbs(T, arm(T, p, art)[3])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'in one hand')


if __name__ == '__main__':
    skies = {'plum over copper': [(y, pk.shade('in_coppersunset', s)) for y, s in ((0, .2), (24, 1.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
