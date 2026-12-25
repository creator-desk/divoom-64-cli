"""corinth-tight-fit: one of the Greece series, held for 4 June 2029. A ship is towed through the Corinth Canal with a pixel or two of water on either side, the whole crew leans in along the rails, and far behind it a very small sailing boat turns circles. For a 64x64 LED panel.

The picture. Noon, seen from high above, so that both walls of the cut are in view: the far cliff in warm brown grey shade with the sunlit ground on top of it, the near one pale buff in the sun, layered, with folds down the face, ledges and a few dry bushes. Between them a narrow band of blue-green water. In it a ship with a rust red hull, a pale rail, a grey deck with three hatches and a white deckhouse with a funnel in the red of the hull, almost as wide as the water. A small tug pulls it to the left on one short line. Four of the crew stand along each rail, one at the bow and one at the stern, in orange, blue, white and yellow. Behind, in the middle of all the empty water, a coral boat no longer than the ship's deckhouse is wide, with a thin white sail and one sailor in the stern, the same boat on all eight headings. No name, letter or flag on any of them.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The ship creeps along, the four at the far rail a step in from the rock, the one at the bow holding out a flat hand to measure the gap. Then the ship drifts a pixel toward the near cliff. Now it is tight on that side: the four there step in, one after another, those at the far rail go back to their places, and the hand measures the other side. Meanwhile the one at the stern has looked back. The little boat is turning a circle, because it can. One head after another turns to see it, from the stern to the bow, until only the one at the bow still looks ahead; the one at the stern waves, and the sailor waves back. That is when the ship drifts to the far cliff again. The four on that side jump in, two and two, and all heads turn to the front.

How the loop closes. The second drift undoes the first, and the last of the crew are back in their places six poses before the end. The camera travels with the ship: the pattern of the cliffs and of the water is 32 columns long and moves one column a pose, so the 32 poses bring it round once, always the same way. The little boat ends its second, smaller circle where it began the first.

The face. The clock stands on the shaded cliff. Behind the clock and the date that cliff shows only its level beds, a step apart and uneven in thickness, which look the same however far they slide; the folds, bushes and everything else that moves begin at row 28, a few rows under the date. The art version has the folds and bushes on the whole height of both cliffs.

Facts, each from a page that was read. The canal company's site: 24.60 metres wide at sea level, 21.00 on the bottom, 8.00 deep on the axis, 6,343 long with the port areas at both ends, the Isthmus up to 79 metres above the sea; its regulations: towing is compulsory for ships of 800 net registered tonnage and over, the width of a ship is not to exceed 18.30 metres, special cases are looked at one by one. An encyclopedia: larger ships have to be towed by tugs, the walls are limestone and stand at about 80 degrees, and the widest ship taken through, in 2019, was 22.5 metres wide.

Sizes. 18 rows of water for 24.6 metres, 1.4 metres to the pixel across. The ship is 15 rows or about 20 metres wide, more than the rule and less than the widest one; the water left is 1 and 2 rows, 1.4 and 2.7 metres. The tug is 8 pixels or 11 metres long, the little boat 7 or about 9.

Where it departs from them. The ship is 37 columns or 51 metres long and would be about three times that at its width. The crew are 3 pixels wide, more than twice life size, so that they can be seen. The cliffs are foreshortened, as from above. The regulations keep ships about a nautical mile apart and have sailing boats without an engine towed; here the little boat is close enough to be in the picture, and sails. There is no bridge, and it is no particular ship.

New here: the ramp `gr_cliff`, one pale rock at noon, and `gr_cliffshade`, the same rock in warm shade; `cliff`, beds and folds that slide past and close after 32 columns; a drift in which the side it goes to moves first and the other a pose later, which keeps the step under the limit.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'corinth-tight-fit'
FRAMES, SPEED = 48, 200
META = {"title": "Tight Fit", "category": "creative",
        "description": "Noon in the Corinth Canal, seen from high above. A small tug draws a ship between two straight pale cliffs with hardly an arm's length of water on either side, and the whole crew leans in along the rails and holds its breath. One after another they look back: far behind, a very small sailing boat is turning circles, simply because it can. Somebody waves. That is when the rock comes closer on the other side. "
                       "#greece #corinth #canal #ship #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'gr_canalwater': pk.make_ramp(['#06343E', '#0C5E68', '#1C8C90', '#58B8B0', '#A6DCD0', '#EEFCF4']),
    'gr_cliff': pk.make_ramp(['#3A3844', '#6A6670', '#A29C92', '#D6C8A6', '#F2E4C0', '#FFFAE8']),
    'gr_cliffshade': pk.make_ramp(['#3A322B', '#594D42', '#887B6B', '#B5A78F', '#DACCAE', '#F4E9CE']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'gr_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_canyon': pk.make_ramp(['#1C2C48', '#34505C', '#5E7458', '#98805A', '#D0A270', '#FAE0B0']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('gr_limewall', 'gr_cliff', 'gr_cliffshade')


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


# ---- the story, pose by pose (32 poses). The camera travels with the ship: ship and tug keep their columns, the cliffs slide by
#      how many rows the ship lies toward the near cliff: 0: one row of water at the far side and two at the near one; 1: the other way round
#      the side it drifts to goes first and the other side a pose later (0.5), so that never more than half of it moves at once
DRIFT = {0: 0, 4: .5, 5: 1, 20: .5, 21: 0}
#      the pose in which each of the crew steps in from the rail and out to it again, the four at the far rail and the four at the near one, bow first
FAR_IN, FAR_OUT = (21, 21, 22, 22), (6, 7, 8, 9)
NEAR_IN, NEAR_OUT = (5, 5, 6, 7), (23, 24, 25, 26)
#      the poses in which each looks back at the little boat, from and to
FAR_BACK = ((15, 21), (14, 21), (12, 22), (11, 22))
NEAR_BACK = ((16, 22), (14, 22), (13, 23), (12, 23))
#      the one at the stern: pose: how
STERN = {0: 'ahead', 10: 'back', 16: 'wave', 17: 'low', 18: 'wave', 19: 'low', 20: 'back', 23: 'ahead'}
#      the flat hand of the one at the bow: toward the far cliff or the near one
BOW = {0: 'far', 5: 'near', 20: 'far'}
#      the little boat: pose: (column and row of its middle, way it heads, how the sailor sits)
BOAT = {0: (57, 9, 'w', 0), 2: (56, 9, 'w', 0), 4: (56, 9, 'sw', 0), 6: (55, 11, 's', 0), 8: (56, 12, 'se', 0), 10: (57, 13, 'e', 0), 12: (59, 12, 'ne', 0), 14: (59, 10, 'n', 0), 15: (59, 8, 'n', 0), 16: (59, 6, 'nw', 0),
        17: (57, 5, 'w', 1), 18: (57, 5, 'w', 2), 19: (56, 5, 'w', 1), 20: (56, 5, 'w', 2), 22: (56, 6, 'sw', 0), 24: (55, 8, 's', 0), 26: (56, 10, 'se', 0), 28: (57, 11, 'e', 0), 30: (59, 10, 'nw', 0)}

LAP = 32                    # the cliffs repeat after so many columns and move one column a pose
WIDE, BEAM, SHIP = 18, 15, 11            # rows of water, rows of ship, column of the ship's bow


def slide(p):
    """The column of the cliffs' own pattern at every pixel: they move to the right as the ship goes to the left."""
    return (XX - p) % LAP


def bumps(u, d, seed, scale):
    """Smooth noise that closes after LAP columns."""
    a = u / LAP
    return vn(u / scale + 7, d, 1.0, seed) * (1 - a) + vn((u - LAP) / scale + 7, d, 1.0, seed) * a


#      the beds of a cliff, from the water up: rows of each and its tone against the others; the first is the pale foot along the waterline
BEDS = ((1, .9), (3, -.7), (3, .1), (4, -.3), (2, .5), (6, 0), (3, .5), (10, .2))
#      the far cliff on the face: thinner beds at its foot, then the still ones behind the clock, a step apart and uneven in thickness
FACEBEDS = ((1, 1.8), (3, .8), (2, 1.7), (5, 1.0), (3, 1.7), (6, .7), (2, 1.7), (7, 1.0), (9, 1.0))
#      gullies that run down the whole face: column at the foot, depth, how far each wanders
GULLIES = ((5, 1.0, 2), (16, .7, -3), (26, 1.2, 2))


def beds(d, table):
    """For each distance from the water: the number of the bed, its tone, and the rows left to its upper edge."""
    n, tone, left, foot = np.zeros((N, N), int), np.zeros((N, N)), np.zeros((N, N)), 0
    for i, (h, t) in enumerate(table):
        on = (d >= foot) & (d < foot + h)
        n[on], tone[on], left[on] = i, t, (foot + h - 1 - d)[on]
        foot += h
    return n, tone, left


def cliff(T, p, d, on, base, relief, plain, rim, ramp='gr_cliff', table=BEDS):
    """One cliff, steep and layered, as seen from above it. d: rows from the water; base: its tone at the foot; plain: where nothing may slide."""
    u = slide(p)
    n, tone, left = beds(d, table)
    s = base + tone * relief + (d * .05 * relief if table is BEDS else 1.2 * np.clip(1 - d / 7, 0, 1))      # light thrown back by the water
    hill = np.zeros((N, N))
    for c, deep, way in GULLIES:
        # a fold in the rock: a dark line, a shaded flank before it and a lit one behind it, wider with height
        at = c + way * np.sin(d * .23 + c) * .8
        off = (u - at + LAP / 2) % LAP - LAP / 2
        wide = 2.2 + d * .12
        hill += np.where(np.abs(off) < .6, -1.1, np.where((off < 0) & (off > -wide), -.45, np.where((off > 0) & (off < wide), .4, 0))) * deep
    bite = bumps(u, n * 3.1, 5, 4.0) > .45
    ledge = np.where(left == 0, .7, 0) * (n > 0)
    T.put(on, ramp, np.where(plain, s, s + (hill + ledge * bite) * relief))
    top = d >= rim
    T.put(on & top, 'gr_dryearth', np.where(d == rim, 7.4 if ramp == 'gr_cliff' else 4.4, 5.8 + np.where(plain, 0, .8 * (bumps(u, d, 9, 3.0) > .55))))


BUSH = {'g': ('gr_canyon', 3.4), 'G': ('gr_canyon', 4.4), 'd': ('gr_canyon', 2.4)}


def bushes(T, p, places, y0, way):
    """Low dry bushes; each is drawn once in every lap of the pattern."""
    for c, d, rows in places:
        for m in (0, 1, 2):
            x = (c + p) % LAP + LAP * (m - 1)
            T.sprite(rows, x, y0 + way * d, BUSH)


LOW, TUFT, WISP = ['.gGG..', 'ggggG.', '.dgdgd'], ['.GG.', 'gggd'], ['gG.', 'dgg']
#      dry bushes on the ledges: column of the pattern, rows from the water to their foot, kind
FARBUSH = ((21, 1, WISP), (9, 10, TUFT), (28, 16, LOW), (14, 20, TUFT))
FACEBUSH = ((21, 1, WISP), (6, 2, TUFT), (30, 1, WISP))
NEARBUSH = ((12, 6, TUFT), (21, 11, LOW), (30, 9, WISP), (3, 18, LOW))


def water(T, p, top):
    r = YY - top
    on = (r >= 0) & (r < WIDE)
    T.put(on, 'gr_canalwater', np.where(r < 1, 2.8, np.where(r < 4, 1.6, np.where(r < 8, 2.0, 2.4))))
    # quiet dashes that stay where the water is
    u = slide(p)
    for c, y, w in ((2, 3, 4), (17, 5, 3), (9, 9, 5), (25, 11, 4), (4, 14, 3), (19, 15, 4)):
        T.lift(on & (r == y) & ((u - c) % LAP < w), .7)


HULL = ('gr_paint_red', 2.8)
RAILS, DECK, LID = ('gr_wool', 7), ('gr_steel', 6.2), ('gr_wool', 5.6)
#      half the beam at each column from the bow
SHAPE = (.5, 1.5, 2.5, 3.5, 4.5, 5.5, 5.5, 6.5, 6.5) + (7.5,) * 26 + (6.5, 5.5)
CREWX = (9, 13, 17, 21)


def foam(T, p, far, near):
    """A thin bow wave at both shoulders and a quiet wake that is left behind with the water."""
    for x, y in ((2, 3), (3, 2), (5, 1)):
        T.dot(SHIP + x - 1, far + y, 'gr_canalwater', 5)
        T.dot(SHIP + x - 1, near + BEAM - 1 - y, 'gr_canalwater', 5)
    u = slide(p)
    for y, c, w in ((4, 0, 4), (4, 16, 3), (10, 9, 4), (10, 24, 3)):
        T.lift((YY == far + y) & (XX >= SHIP + len(SHAPE)) & (XX < SHIP + len(SHAPE) + 9) & ((u - c) % LAP < w), 1.2)


def ship(T, p, top):
    """The ship. Gives the rows of its far and of its near half: the same but for the one pose in which it drifts."""
    lie = at_pose(DRIFT, p)
    far, near = top + 1 + int(lie), top + 1 + int(lie + .5)
    x, y = XX - SHIP, np.where(YY - far <= BEAM // 2, YY - far, YY - near)
    half = np.zeros((N, N))
    for i, h in enumerate(SHAPE):
        half[:, SHIP + i] = h
    v = np.abs(y + .5 - BEAM / 2)
    foam(T, p, far, near)
    inner = np.minimum(np.minimum(half - 1, np.roll(half, 1, 1)), np.roll(half, -1, 1))
    T.put(v < half, *HULL)
    T.put(v < inner, *RAILS)
    inner = np.minimum(np.minimum(inner - 1, np.roll(inner, 1, 1)), np.roll(inner, -1, 1))
    T.put(v < inner, *DECK)
    # three hatches, unlike in length, each lid with a lit upper and a shaded lower edge
    for a, w in ((8, 3), (13, 5), (20, 2)):
        lid = (x >= a) & (x < a + w) & (y >= 6) & (y <= 8)
        T.put(lid, *LID)
        T.put(lid & (y == 8), 'gr_wool', 3.6)
    # the deckhouse with the bridge in front, and the funnel
    T.put((x >= 25) & (x <= 29) & (y >= 3) & (y <= 11), 'gr_fencewhite', 7.4)
    T.put((x >= 25) & (x <= 29) & (y == 11), 'gr_fencewhite', 5.0)
    T.put((x == 25) & (y >= 4) & (y <= 10), 'gr_denim', 2.4)
    T.put((x >= 27) & (x <= 28) & (y >= 6) & (y <= 8), *HULL)
    T.put((x == 28) & (y >= 6) & (y <= 7), 'gr_hair', 1.4)
    return far, near


WEAR = {'o': ('gr_tangerine', 5.4), 'b': ('gr_boatblue', 4.4), 'w': ('gr_fencewhite', 9), 'y': ('gr_cloth_yellow', 6.4)}
DARK = {'o': ('gr_tangerine', 3.0), 'b': ('gr_boatblue', 2.2), 'w': ('gr_fencewhite', 5), 'y': ('gr_cloth_yellow', 3.8)}
SKINS = (('gr_skinlight', 5.4), ('gr_skinwheat', 5.6), ('gr_skinchestnut', 5.4), ('gr_skincoffee', 5.0))
HAIRS = (('gr_hair', .8), ('gr_hair', 3.4), ('gr_hair', 8.6), ('gr_ginger', 3.4))
#      overall, skin, hair
FAR = (('b', 1, 0), ('y', 3, 0), ('o', 0, 1), ('w', 2, 0))
NEAR = (('o', 2, 0), ('w', 1, 1), ('y', 0, 3), ('b', 1, 2))


def person(T, x, y, way, who, back):
    """One of the crew from above: boots at the rail (row y), shoulders, and the head farthest in. way: 1 inward is down, -1 up. The face shows on the side they look to."""
    wear, skin, hair = who
    for i in (0, 1, 2):
        T.dot(x + i, y + way, *WEAR[wear])
        if i < 2:
            T.dot(x + i + (1 if not back else 0), y, *DARK[wear])
    a, b = (SKINS[skin], HAIRS[hair]) if not back else (HAIRS[hair], SKINS[skin])
    T.dot(x + back, y + 2 * way, *a)
    T.dot(x + 1 + back, y + 2 * way, *b)


def stepped(p, ins, outs):
    """Is this one a step in from the rail at pose p?"""
    return ins <= p < outs if ins < outs else not outs <= p < ins


def crew(T, p, far, near):
    for i, c in enumerate(CREWX):
        (a, b), (e, f) = FAR_BACK[i], NEAR_BACK[i]
        person(T, SHIP + c - 1, far + 2 + stepped(p, FAR_IN[i], FAR_OUT[i]), 1, FAR[i], a <= p < b)
        person(T, SHIP + c, near + 12 - stepped(p, NEAR_IN[i], NEAR_OUT[i]), -1, NEAR[i], e <= p < f)
    # at the bow, a flat hand held out toward the rock
    x, y = SHIP + 3, far + 7
    how = at_pose(BOW, p)
    person(T, x, y + 1, -1, ('y', 1, 0), False)
    s = -1 if how == 'far' else 1
    T.dot(x + 3, y, *WEAR['y'])                                      # shoulder, sleeve and hand, edge to edge
    T.dot(x + 3, y + s, *WEAR['y'])
    T.dot(x + 3, y + 2 * s, *SKINS[1])
    # at the stern, looking ahead or back
    how = at_pose(STERN, p)
    x, y = SHIP + 31, far + 8
    person(T, x, y, -1, ('y', 3, 0), how != 'ahead')
    if how in ('wave', 'low'):
        # the arm swings on the inside of the rail, sleeve and hand edge to edge
        low = how == 'low'
        T.dot(x + 3 - low, y - 1 + low, *WEAR['y'])
        T.dot(x + 3 - low, y + low, *SKINS[3])


#      the tug from above: pointed bow, straight sides, square stern where the line is made fast; wheelhouse forward, funnel behind it
TUG = ['..kkkkkk', '.kGwwGGk', 'kGGwwoGk', '.kGssGGk', '..kkkkkk']
TUGS = {'k': ('gr_boatblue', .6), 'G': ('gr_mustard', 5.6), 'w': ('gr_fencewhite', 8.4), 's': ('gr_fencewhite', 5.0), 'o': ('gr_hair', .8)}


def tug(T, y0):
    T.sprite(TUG, 0, y0 + 9, TUGS)
    T.put((YY == y0 + 7) & (XX >= 7) & (XX <= SHIP), 'gr_wool', 8.4)
    for x, y, light in ((0, 5, 5.6), (1, 4, 5.6), (0, 9, 5.6), (1, 10, 5.6), (9, 5, 4.4), (10, 5, 4.4), (9, 9, 4.4), (10, 9, 4.4)):          # bow wave and wake
        T.dot(x, y0 + y, 'gr_canalwater', light)


BOATS = {'c': ('gr_coral', 5), 'i': ('gr_wool', 8), 'w': ('gr_limewall', 10), 'b': ('gr_boatblue', 4), 'h': ('gr_hair', .8), 's': ('gr_skinwheat', 6.6)}
#      the little boat from above: pointed bow, square stern, a sailor of two pixels aft (hair, blue shirt), and the sail let out to leeward from the mast (the wind blows toward the far cliff). Three drawings, mirrored for the other headings: one and the same boat all the way round
WEST = ['....ww.', '..ww...', '.cccccc', 'ciiibhc', '.cccccc']
SOUTHWEST = ['...w...', '..w.cc.', '..wchcc', '.wcibc.', '.ciic..', 'ciic...', 'ccc....']
NORTH = ['.c...', 'cic..', 'cicw.', 'cicw.', 'cbc.w', 'chc.w', 'ccc..']
NORTHWEST = ['ccc.....', 'ciicw...', '.ciicww.', '..cibc.w', '...chcc.', '....cc..']


def mirror(rows):
    return [r[::-1] for r in rows]


VIEWS = {'w': WEST, 'e': mirror(WEST), 'sw': SOUTHWEST, 'se': mirror(SOUTHWEST), 'n': NORTH, 's': NORTH[::-1], 'nw': NORTHWEST, 'ne': mirror(NORTHWEST)}


def boat(T, p, top):
    x, y, way, arm = at_pose(BOAT, p)
    rows = VIEWS[way]
    x0, foot = x - len(rows[0]) // 2, top + y + len(rows) // 2
    T.sprite(rows, x0, foot, BOATS)
    if arm:                                                          # the sailor waves: sleeve and hand over the side
        T.dot(x0 + 4, foot, *BOATS['b'])
        T.dot(x0 + 3 + arm, foot + 2 - arm, *BOATS['s'])


def scene(p, art):
    p = p % BEATS
    T = Tones()
    top = 24 if art else 32
    far, near = top - 1 - YY, YY - top - WIDE
    if art:
        cliff(T, p, far, far >= 0, 2.6, .8, np.zeros((N, N), bool), 21, 'gr_cliffshade')
    else:
        cliff(T, p, far, far >= 0, 0, 1.0, YY < 28, 29, 'gr_cliffshade', FACEBEDS)
    bushes(T, p, FARBUSH if art else FACEBUSH, top - 1, -1)
    cliff(T, p, near, near >= 0, 4.2, 1.0, np.zeros((N, N), bool), 21)
    bushes(T, p, NEARBUSH, top + WIDE, 1)
    water(T, p, top)
    lies = ship(T, p, top)
    crew(T, p, *lies)
    tug(T, lies[0])
    boat(T, p, top)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tight fit')


if __name__ == '__main__':
    skies = {'the far cliff in shade': [(y, pk.shade('gr_cliffshade', 1.75)) for y in (0, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
