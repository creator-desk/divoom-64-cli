"""pedal-sculpture-race: a big home-made fish on bicycle wheels, four people pedalling in its back, rolls down a ramp into the harbour of Baltimore, wobbles, floats, and begins to swish its tail; one of the Maryland series, for Saturday 6 May 2028, on a 64x64 LED panel.

The picture. Bright midday in a harbour basin. Behind it stands a quiet row of brick houses with chimneys, at the right the quay comes forward to us, at the left a wooden ramp falls one row in six columns into blue water and goes on under it, paler the deeper it lies. The fish fills the width: a coral head with one big plain eye and a mouth shut in a calm line, a body of large sewn patches in sea green, mustard, lilac, coral and leaf green, a small back fin, a tail on a steel hinge, two bicycle wheels, a yellow float along its side. In its back sit four people in orange life vests, each with both feet out of sight on the pedals and a hand on a bar: black hair in puffs with a coral tie, a red beard, long brown hair, a silver bob. Their helmets hang on hooks along the fish's side. On the quay small people in hats.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The fish stands on the ramp, its front wheel just wet. It rolls, dips its nose, drops in with a splash and sinks to its float. It rocks once stern down, once nose down, and lies still. The four pedal like mad, up and down in turn, the wheels go round under the water, and nothing happens. Then the tail gives one swish, and another, and the fish moves; on the quay the hats go up, one after another. It moves one column too far: its nose meets the soft black fender on the quay wall, which gives, and the fish half shuts its eye. The harbour is shorter than the fish is happy.

How the loop closes. The bump sends it back. They pedal backwards, the wheels turn the other way, the stern climbs the ramp, and by the time the last hat is back on its own head the fish stands dripping where it started, and nobody sees a reason not to do it again. Every hat comes down on the head it left. The loop is shown from the moment the hats are in the air.

The face. The light text pair stands on the deep upper sky; the houses begin under the date and nothing changes at x 10-54 above row 28. The highest head reaches row 29. The art version lifts the basin by five rows and moves the far quay up by nineteen, so that the houses are seen whole and six people stand along the far edge instead of one; the brick of the face is darker, because the riders' heads stand before it; the fish has the same size in both.

Facts, each from a page that was read. American Visionary Art Museum, rules of the kinetic sculpture race: sculptures are human-powered; at most 8 feet wide, 13 feet high and 35 feet long; one or more pilots; a life jacket for everybody before a water crossing begins; an approved bicycle helmet for each pilot on the sculpture. The race's own history page: held since 1999, since 2002 on the last weekend of April or the first of May, on pavement, sand, mud and water, with a water entry at Canton Waterfront Park. City of Baltimore, notice on traffic: the first Saturday of May in 2026, a course of 15 miles. Visit Baltimore: a loop of 15 miles through streets, the harbour and muddy parks, most entries going into the water at Canton around lunchtime. Maryland Historical Trust, Fells Point Historic District: a harborside community of brick houses of two and a half and three and a half storeys.

Sizes. The scale is that of the four riders, about 12 px to the metre: head 7 rows, a wheel 9 px across for 0.7 m, one seat every 8 px, 0.67 m. The fish is 46 px long and 14 high in the body, 3.8 m, and 28 rows, 2.3 m, from tyre to the crown of a head: well inside the rules, and half as long as a real fish for four would be, because at full length the riders would be specks. The people on the quay are 9 px without the hat and stand farther off. The houses are 13 to 16 rows high with the hats before them and are not to the fish's scale.

Where it departs from them. The fish is nobody's entry: it is made up here. The place is not drawn from life either; there is no known building, no ship and no sign. A real crew wears its helmets on the road, and goes out by the ramp it came in by only after a lap on the water.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pedal-sculpture-race'
FRAMES, SPEED = 48, 200
META = {"title": "The Fish Goes In", "category": "creative",
        "description": "A Saturday in May at the harbour in Baltimore, Maryland, and the race of home-made pedal sculptures has reached the water. A big patchwork fish on bicycle wheels rolls down the ramp with four people pedalling in its back. It dips its nose, drops in, wobbles, floats. All four pedal like mad and nothing happens. Then the tail gives a swish, and another, and on the quay the hats go up. The harbour turns out to be shorter than the fish is happy: it bumps its nose on the soft fender, blinks, and rolls backwards up the ramp to do it all again. "
                       "#maryland #baltimore #fish #bicycle #pixelart"}
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- set by the opener of this series
    'md_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'md_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'md_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'md_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'md_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'md_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'md_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'md_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'md_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'md_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'md_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'md_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'md_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('md_fountainnoon',)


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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan, in rows of the face version. WATER is the row in which the water cuts the fish; the art version lifts the harbour and opens the houses above it
WATER = 58
LIFT = {False: 0, True: 5}
SHORE = {False: 41, True: 22}                                                # the far quay's upper edge
QUAY = 56                                                                    # from this column on, the quay at the right
START = 22


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the fish's way: pose: (column of its tail's end, rows above its place afloat, rows its nose lies below its tail)
WAY = {0: (1, 5, 5), 1: (0, 5, 5), 3: (1, 5, 5), 4: (2, 5, 6), 5: (3, 4, 6), 6: (4, 3, 7), 7: (4, 2, 7), 8: (5, 1, 6), 9: (6, 0, 4), 10: (7, -1, 1), 11: (8, 0, -2), 13: (8, 0, 2), 15: (8, 0, 0),
       23: (9, 0, 0), 25: (8, 0, 0), 26: (7, 0, 1), 27: (6, 1, 2), 28: (5, 2, 3), 29: (4, 3, 4), 30: (3, 4, 5), 31: (2, 5, 5)}
TAIL = {0: 'mid', 18: 'far', 19: 'mid', 20: 'near', 21: 'mid', 22: 'far', 23: 'mid', 24: 'near', 25: 'mid'}
#        who of the four is one row up, pose by pose: afloat they pedal like mad
BOB = {0: (), 15: (0, 2), 16: (1, 3), 17: (0, 2), 18: (1, 3), 19: (0,), 20: (2,), 21: (1,), 22: (3,), 23: (), 24: (0, 2), 25: ()}


class Fish:
    """Where every part of the fish is at pose p. Its own columns run from 0 at the tail's end to 45 at the nose, its rows from 0 at the back to 13 at the belly."""

    def __init__(self, p, art):
        self.x, up, self.tilt = at_pose(WAY, p)
        self.y = WATER - LIFT[art] - 12 - up
        self.u = XX - self.x
        self.v = YY - self.y - np.round(self.tilt * (self.u - 23) / 45.0)

    def at(self, u, v):
        """Column and row on the panel of the fish's place (u, v)."""
        return self.x + u, self.y + v + int(np.round(self.tilt * (u - 23) / 45.0))


BACK = ((8, 5), (10, 4), (13, 2), (17, 1), (21, 0), (36, 0), (40, 1), (42, 2), (44, 4), (45, 6))
BELLY = ((8, 9), (10, 10), (13, 11), (17, 12), (21, 13), (36, 13), (40, 12), (42, 11), (44, 10), (45, 8))
SEATS = (15, 23, 31, 39)
WHEELS = (15, 33)
HUNG = (14, 20, 26, 32)
HATS = (('md_cloth_yellow', 5.0), ('md_coral', 5.4), ('md_shirtblue', 5.0), ('md_youngleaf', 5.4))

SKY = {False: ((0, 0), (12, 0), (25, .2), (31, 2.4), (37, 4.6)), True: ((0, 3.0), (8, 4.4), (20, 6.4))}
#        the houses at the harbour: first and last column, roof row on the face, ramp, step
HOUSES = ((0, 7, 30, 'md_rowbrick', 3.0), (8, 16, 27, 'md_brick', 3.6), (17, 24, 29, 'md_rowbrick', 3.4), (25, 34, 28, 'md_brick', 3.2), (35, 42, 30, 'md_rowbrick', 3.0), (43, 52, 27, 'md_brick', 3.6), (53, 63, 29, 'md_rowbrick', 3.2))


def harbour(T, p, art):
    s = SHORE[art]
    T.put(YY < s, 'md_fountainnoon', whole(np.interp(YY, *zip(*SKY[art])), 4))
    for i, (x0, x1, roof, name, step) in enumerate(HOUSES):
        r = roof - (22 if art else 0)
        on = (XX >= x0) & (XX <= x1) & (YY >= r) & (YY < s)
        step += 1.0 if art else -.6 if name == 'md_brick' else -1.0           # on the face the four heads stand before this wall: it is darker than red hair and lighter than black
        T.put(on, name, step)
        T.put(on & (YY == r), 'md_steel', 3.0 + (i % 2) * .6)
        T.put(on & (XX == x1), name, step - .8)
        for y in range(r + 2, s - (12 if art else 9), 5):                    # sash windows, three to a floor; the wall behind the heads stays plain
            for x in (x0 + 1, x0 + 4 - (x1 - x0 < 8), x0 + 7 - 2 * (x1 - x0 < 8)):
                T.put((XX == x) & (YY >= y) & (YY <= y + 2), *(('md_steel', 2.4) if art else (name, step - 1.4)))
                T.put((XX == x) & (YY == y), name, step + (1.6 if art else 1.2))
        T.put((XX >= x0 + 2) & (XX <= x0 + 3) & (YY >= r - 2) & (YY < r), name, step - (1.6 if art else .6))
    if art:                                                                  # three painted doors between the people
        for x, name, step in ((22, 'md_seaglaze', 3.0), (41, 'md_shirtblue', 3.0), (52, 'md_mustard', 3.6)):
            T.put((XX >= x) & (XX <= x + 2) & (YY >= s - 6) & (YY < s), name, step)
            T.put((XX >= x) & (XX <= x + 2) & (YY == s - 7), 'md_limestone', 3.4)
    T.put((YY >= s) & (YY < s + 1), 'md_limestone', 4.6)
    T.put((YY >= s + 1) & (YY < s + (6 if art else 3)), 'md_greystone', 3.8)
    w = s + (6 if art else 3)
    d = YY - w
    wet = d >= 0
    T.put(wet, 'md_fountainnoon', whole(np.interp(d, (0, 8, 20, 34), (4.8, 4.3, 3.7, 3.2) if art else (5.4, 5.0, 4.4, 4.0)), 4))
    T.put(wet & (d % 3 == 1) & (vn(XX / 5.0 + d, d * 1.7, 1.0, 5) > .66), 'md_fountainnoon', 5.0)


#        how many columns the water runs up the ramp when the fish has gone in and when its tail beats
LAP = {0: 0, 8: 1, 9: 2, 10: 4, 11: 5, 12: 3, 13: 2, 18: 3, 19: 2, 20: 4, 21: 2, 22: 3, 23: 2, 24: 4, 25: 2, 28: 1, 29: 0}


FALL = 6.0                                                                   # columns in which the ramp falls by one row


def wet_from(e, p):
    """The column from which on the ramp lies under water, e rows below the fish's waterline; it leans a little, as the plank joints do."""
    return 20.6 - .5 * e - at_pose(LAP, p)


def ramp(T, p, art):
    e = YY + LIFT[art] - WATER
    far, near = np.round(-13.4 + XX / FALL), np.round(-1.8 + XX / FALL)
    edge = wet_from(e, p)
    on = (e >= far) & (e <= near)
    dry = XX < edge
    T.put((e > near) & (e <= near + 2) & dry, 'md_honeywood', 1.8)
    T.put(on & dry, 'md_honeywood', whole(3.5 - .5 * (np.floor(XX + .5 * e) % 5 == 0), 2))
    T.put(on & dry & (e == far), 'md_honeywood', 4.0)
    T.put(on & dry & (XX >= edge - 3), 'md_honeywood', 2.8)
    T.put((e >= far) & (e <= near + 2) & ~dry & (XX < edge + 1), 'md_fountainnoon', 8.0)
    return on & ~dry & (XX >= edge + 1), XX - edge


TAILS = {'near': ['tt......', 'ttt.....', '.ttt....', '.tttt...', '..tttttt', '...ttttt', '..tttttt', '.tttt...', '.ttt....', 'ttt.....', 'ttt.....', 'tt......'],
         'mid': ['........', '...tt...', '...ttt..', '....ttt.', '....tttt', '....tttt', '....tttt', '....ttt.', '...ttt..', '...tt...', '........', '........'],
         'far': ['.TT.....', '.TTT....', '..TTT...', '..TTTTT.', '...TTTTT', '..TTTTTT', '..TTT...', '.TTT....', '.TT.....', '........', '........', '........']}


#        the patches: above and below a seam that wanders along the side, (from which column on, ramp, step)
PIECES = (((0, 'md_cloth_plum', 6.4), (13, 'md_seaglaze', 5.4), (22, 'md_mustard', 5.4), (30, 'md_cloth_plum', 6.4), (35, 'md_coral', 6.0)),
          ((0, 'md_cloth_plum', 6.4), (12, 'md_coral', 6.0), (18, 'md_cloth_green', 6.4), (27, 'md_seaglaze', 5.4), (35, 'md_coral', 6.0)))


def fish(T, F, p):
    top, low = np.round(np.interp(F.u, *zip(*BACK))), np.round(np.interp(F.u, *zip(*BELLY)))
    T.sprite(TAILS[at_pose(TAIL, p)], F.x, F.at(3, 12)[1], {'t': ('md_cloth_plum', 6.4), 'T': ('md_cloth_plum', 5.4)})
    # the fin on its back, behind the last seat
    x, y = F.at(9, 4)
    T.sprite(['tt...', 'ttt..', '.ttt.', '.tttt', '..ttt'], x - 1, y, {'t': ('md_coral', 5.4)})
    riders(T, F, p)
    body = (F.u >= 8) & (F.u <= 45) & (F.v >= top) & (F.v <= low)
    seam = 6.5 + (F.u >= 26)
    for lower, a, name, step in ((k, *piece) for k in (0, 1) for piece in PIECES[k]):
        T.put(body & (F.u + (F.v < 3) >= a) & ((F.v > seam) == lower), name, whole(step + .8 * (F.v < top + 2) - 1.0 * (F.v > low - 3), 2))
    T.lift(body & (F.v == np.floor(seam) + 1) & (F.u % 2 == 0) & (F.u > 13) & (F.u < 35), -1.2)
    # the hinge
    for u, v in ((8, 6), (8, 7), (9, 6), (9, 7)):
        T.dot(*F.at(u, v), 'md_steel', 3.0 if u == 8 else 7.0)
    # one big plain eye and a mouth shut in a calm line
    x, y = F.at(40, 5)
    T.sprite(['.lll.', 'lllll', 'wwkkw', 'wwkkw', '.www.'] if p == 24 else ['.www.', 'wwwww', 'wwkkw', 'wwkkw', '.www.'], x - 2, y + 1, {'w': ('md_wadsilver', 7.4), 'l': ('md_coral', 5.0), 'k': ('md_steel', .6)})
    for u, v in ((45, 8), (44, 9), (43, 9), (42, 8)):
        T.dot(*F.at(u, v), 'md_coral', 3.2)
    # their helmets hang along its side
    for u, h in zip(HUNG, HATS):
        x, y = F.at(u, 5)
        T.sprite(['..d..', '.hhh.', 'hhhhh', 'HHHH.'], x - 2, y, {'h': h, 'd': ('md_steel', 4.0), 'H': (h[0], h[1] - 1.4)})
    # the float at its side
    f = (F.u >= 19) & (F.u <= 29) & (F.v >= 10) & (F.v <= 12) & ~(((F.u == 19) | (F.u == 29)) & (F.v != 11))
    T.put(f, 'md_cloth_yellow', np.where(F.v == 10, 5.4, np.where(F.v == 11, 4.8, 4.0)))
    # the wheels, whole and round
    for n, u in enumerate(WHEELS):
        x, y = F.at(u, 13)
        r = np.hypot(XX - x, YY - y)
        T.put(r < 3.6, 'md_wadsilver', 3.4)
        # a wheel of nine columns turns 14 degrees for each column it rolls; afloat the pedals turn it on the spot
        for k in range(5):                                                   # five thin spokes, so that no pose has a cross or a clock's hands in it
            t = np.radians(14 * F.x + 216 / 14 * np.clip(p - 11, 0, 14) + 20 * n + 72 * k + 24)
            for q in (1.4, 2.0, 2.6, 3.2):
                T.dot(x + q * np.cos(t), y + q * np.sin(t), 'md_wadsilver', 1.8)
        T.put((r >= 3.6) & (r < 4.6), 'md_steel', 3.4)
        T.dot(x, y, 'md_steel', 2.0)


FOLK = [{'k': ('md_hair', .6), 'K': ('md_coral', 5.0), 's': ('md_skincoffee', 4.7), 'm': ('md_skincoffee', 4.0), 'e': ('md_hair', .2), 'c': ('md_cloth_white', 7.0)},
        {'k': ('md_ginger', 4.8), 'K': ('md_ginger', 4.2), 's': ('md_skinlight', 5.4), 'm': ('md_skinlight', 4.4), 'e': ('md_hair', .8), 'c': ('md_cloth_plum', 5.0)},
        {'k': ('md_hair', 3.0), 'K': ('md_hair', 2.4), 's': ('md_skinchestnut', 5.0), 'm': ('md_skinchestnut', 4.2), 'e': ('md_hair', .2), 'c': ('md_cloth_green', 5.0)},
        {'k': ('md_hair', 9.0), 'K': ('md_hair', 8.0), 's': ('md_skinwheat', 5.6), 'm': ('md_skinwheat', 4.8), 'e': ('md_hair', .8), 'c': ('md_cloth_yellow', 6.0)}]
HEADS = [['.kk.kk..', 'kkkkkk..', 'kkKkkk..', '.kksss..', '..kses..', '..ssssn.', '..ssmm..', '..ssss..'],
         ['........', '..kkkk..', '.kkkkk..', '.kksss..', '.kkses..', '.ksssn..'.replace('sn.', 'ssn'), '..kkmm..', '..kkkk..'],
         ['........', '..kkkk..', '.kkkkk..', '.kksss..', '.kkses..', '.kksssn.', '.kksmm..', '.kksss..'],
         ['........', '..kkkk..', '.kkkkk..', '.kksss..', '.kkses..', '.kksssn.', '.kksmm..', '.Kssss..']]
TRUNK = ['...oo...', '.occoo..', '.occo.hh', '.oocccch', '.ooooo.b', '.ooooo.b']


def riders(T, F, p):
    up = at_pose(BOB, p)
    for i, u in enumerate(SEATS):
        x, y = F.at(u, int(round(np.interp(u, *zip(*BACK)))))
        k = {**FOLK[i], 'n': FOLK[i]['s'], 'h': FOLK[i]['s'], 'o': ('md_tangerine', 5.4), 'b': ('md_steel', 5.0)}
        T.sprite(TRUNK, x - 4, y - (i in up), k)
        T.sprite(HEADS[i], x - 4, y - 6 - (i in up), k)


# ---- the quay at the right and those who watch
#        small people in the distance, five columns wide, a column for the thrown arm to the left of them: at rest, and with that arm up; the hat is drawn apart. An arm is four pixels from shoulder to hand up and down, a child's three
STAND = ['..kkk.', '..sss.', '..sss.', '.ccccc', '.ccccc', '.ccccc', '.sjjjs', '..j.j.', '..j.j.']
THROW = ['s.kkk.', 'c.sss.', 'c.sss.', '.ccccc', '..cccc', '..cccc', '..jjjs', '..j.j.', '..j.j.']
STAND_CHILD = ['..kkk.', '..sss.', '..sss.', '.ccccc', '.ccccc', '.sjjjs', '..j.j.']
THROW_CHILD = ['..kkk.', 's.sss.', 'c.sss.', '.ccccc', '..cccc', '..jjjs', '..j.j.']
#        column of the left arm, foot row, child, skin, hair, coat, trousers, hat, the pose in which the hat goes up; the last two rows of the table stand at the right on both versions
CROWD = [(1, 21, 0, ('md_skinwheat', 5.6), ('md_hair', 1.0), ('md_cloth_teal', 5.0), ('md_denim', 3.0), ('md_straw', 6.0), 20),
         (8, 21, 1, ('md_skincoffee', 4.7), ('md_hair', .6), ('md_cloth_yellow', 5.4), ('md_denim', 2.0), ('md_shirtblue', 5.0), 22),
         (15, 21, 0, ('md_skinlight', 5.4), ('md_ginger', 3.0), ('md_shirtblue', 3.0), ('md_steel', 3.0), ('md_cloth_green', 5.0), 21),
         (27, 21, 0, ('md_skinumber', 5.0), ('md_hair', .6), ('md_coral', 5.4), ('md_steel', 2.4), ('md_mustard', 6.0), 23),
         (34, 21, 1, ('md_skinolive', 5.0), ('md_hair', 3.0), ('md_shirtblue', 5.4), ('md_denim', 2.0), ('md_coral', 6.0), 20),
         (45, 21, 0, ('md_skinchestnut', 5.0), ('md_hair', 8.6), ('md_cloth_green', 5.0), ('md_steel', 3.0), ('md_cloth_plum', 6.0), 21)]
NEAR = [(55, 43, 0, ('md_skinolive', 5.0), ('md_hair', 1.0), ('md_cloth_teal', 5.0), ('md_denim', 2.0), ('md_straw', 6.0), 20),
        (59, 49, 1, ('md_skincoffee', 4.7), ('md_hair', .6), ('md_cloth_yellow', 5.6), ('md_denim', 3.0), ('md_coral', 5.4), 22)]
FAR = {True: CROWD,
       False: [(1, 40, 0, ('md_skinlight', 5.4), ('md_ginger', 3.0), ('md_shirtblue', 3.0), ('md_steel', 3.0), ('md_cloth_green', 5.4), 21)]}   # one only: a second would touch the first rider's hair
FLIGHT = ((0, 4, 7, 9, 9, 7, 4, 0), (0, 2, 3, 4, 4, 3, 2, 0))                  # rows a hat flies up, pose by pose; a child throws lower


def crowd(T, p, who):
    for x, foot, child, skin, hair, coat, legs, hat, when in who:
        t = p - when
        up = FLIGHT[child][t] if 0 <= t < 8 else 0
        rows = ((THROW, STAND), (THROW_CHILD, STAND_CHILD))[child][not 0 <= t < 7]
        k = {'s': skin, 'k': hair, 'c': coat, 'j': legs}
        T.sprite([r[:5] for r in rows] if x == 55 else rows, x - 1, foot, k)   # the one beside a child stands sideways, the far arm hidden
        y = foot - len(rows) + 1 - up
        T.sprite(['.hh.', 'hhhh'] if t in (3, 5) else ['.hhh.', 'hhhhh'], x, y - (up > 0), {'h': hat})


def quay(T, p, art):
    up = LIFT[art]
    y = YY + up
    T.put((XX >= QUAY) & (YY >= SHORE[art]), 'md_greystone', 6.0)
    T.put((XX >= QUAY) & (y == 50), 'md_limestone', 5.4)
    T.put((XX >= QUAY) & (y > 50), 'md_greystone', np.where((y - 51) % 4 == 0, 2.6, 3.6))
    soft = at_pose({0: 0, 23: 1, 25: 0}, p)
    T.put((XX >= QUAY - 1 + soft) & (XX <= QUAY) & (y >= 51) & (y <= 56), 'md_steel', 1.0)


#        the splash: pose: (columns from the nose's foot, rows above the water) of its drops, then its foam
def splash(T, F, p, art):
    line = WATER - LIFT[art]
    x = F.x + 44
    for q, drops in {7: ((3, 1), (5, 2)), 8: ((3, 2), (5, 4)), 9: ((3, 2), (4, 5)), 10: ((3, 4),)}.items():
        if p == q:
            for a, b in drops:
                T.put((XX == x + a) & (YY >= line - b - 1) & (YY <= line - b), 'md_fountainnoon', 8.4)
    if 7 <= p <= 11:
        T.put((YY == line) & (XX < QUAY - 1) & (XX >= x - 4) & (XX <= x + 3 + p % 2) & (XX % 4 > 0), 'md_fountainnoon', 7.2)
    if 9 <= p <= 27:                                                         # the line where the water touches the hull
        soft = 7.0 if p < 13 else 6.2
        a, b = F.x + 11, F.x + 44
        T.put((YY == line + 1) & (XX >= a) & (XX <= b) & (np.abs(XX - F.x - 15) > 4) & (np.abs(XX - F.x - 33) > 4) & ((XX + p // 2) % 7 < 5), 'md_fountainnoon', soft)
    if 18 <= p <= 25:                                                        # what the tail stirs
        a = at_pose({18: 3, 20: 5, 22: 3, 24: 5}, p)
        T.put((YY == line + 2) & (XX >= 14 + a) & (XX <= 19), 'md_fountainnoon', 6.4)


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    harbour(T, p, art)
    sunk, far_in = ramp(T, p, art)
    quay(T, p, art)
    crowd(T, p, FAR[art])
    crowd(T, p, [(w[0], w[1] - LIFT[art], *w[2:]) for w in NEAR])
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the boards go on under water, paler the deeper they lie
    deep = np.where(far_in < 7, .42, np.where(far_in < 13, .3, .18))[..., None]
    im = np.where((sunk & (XX < 37))[..., None], (1 - deep) * im + deep * np.array(rgb(pk.shade('md_honeywood', 4.0))), im)
    F = Fish(p, art)
    W = Tones()
    fish(W, F, p)
    top = im.copy()
    W.lay(top)
    line = WATER - LIFT[art]
    under = (YY > line) & ((XX > wet_from(YY - line, p)) | (7 <= p <= 28)) & (W.name >= 0)
    top[under] = .4 * top[under] + .6 * im[under]
    D = Tones()
    splash(D, F, p, art)
    D.lay(top)
    return top


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the fish goes in')


if __name__ == '__main__':
    skies = {'the sky over the harbour': [(y, pk.shade('md_fountainnoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
