"""soft-shell-night: one lamp in a wooden shed over the Chesapeake Bay, a full moon in the doorway, and a crabber on the night watch who leans over a shallow tank where a blue crab backs out of its own shell; for 7 May 2028 in the Maryland series, on a 64x64 LED panel.

The picture. A boarded wall in warm lamplight. At the right an open doorway: a round moon over dark blue water, its road on the ripples, a strip of the walk outside. In front of it a long wooden tray on legs with a hand's breadth of clear water, seen a little from above and running out of the picture at the right. At its left end stands a woman of about forty in orange bib overalls, a dark green jumper and a grey knitted hat, a blue enamel mug in one hand, a bushel basket before her.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A dark olive crab with blue claws sits in the light and she is about to drink. The shell parts at the back. The crab pushes itself out backwards, a little, stops, a little more, stops; after each push she leans closer, and the mug stays where it was, a hand below her mouth. The old shell grows paler as it empties and never moves. When the claws are out the crab walks sideways and sits down beside its old shell. She straightens up and at last she drinks, and the crab drinks too, for that is how it grows: it swells to one size larger than what it came out of. Then it wanders off. The next crab sidles up to the empty shell, politely, as if it were company. She sets the mug on the rim, lifts the old shell out and drops it in the basket. The one that came to keep it company is alone in the light.

How the loop closes. It moves into the free place, she takes up the mug again, and it is that crab's turn. The tray goes on past the edge of the picture, so the one that is done leaves where the next one comes from; the shell goes down behind the rim of the basket. Nothing comes back that was gone.

The face. The light text pair stands on the boards, above the lamp's glow. The doorway begins at column 45, right of the longest date; moon, frame and lamp stand still. The woman's hat stays below row 28 when she stands upright. The art version lifts tray and woman by eight rows, hangs the lamp from the roof over the middle of the wall, lights the wall more and shows the front board and the legs of the tray.

Facts, each from a page that was read. Bulletin of the United States Bureau of Fisheries, volume 36, on the life history of the blue crab: the hind part of the body comes out first through a gap at the back of the shell, by rhythmic throbbing movements, the claws last; once the shell has parted the rest takes about a quarter of an hour; a crab 3.5 inches wide measured 4.0 the instant it was out, and from one stage to the next the width grows by about a third. Virginia Institute of Marine Science, manual for handling and shedding blue crabs: a splitting crab is out within 2 to 3 hours; it is fully expanded after 15 minutes to several hours; wooden tanks of 4 by 8 feet, water 4 inches deep, the top about 30 inches from the floor, about waist level; the tanks are looked through every 4 to 6 hours, at least once before dawn, since most shedding is at night; crabbers hold that the full moon brings it on, though no data support them. Southern Regional Aquaculture Center with Louisiana Sea Grant: the crab backs out of the old shell; tanks are checked every few hours round the clock. Maryland Department of Natural Resources: shell olive to bluish green, claws bright blue; it takes in much water after the shed and so grows; the new shell begins to harden within 2 hours. Chesapeake Bay Foundation: the season for soft crabs runs from May to late September. U.S. Naval Observatory: full moon on 8 May 2028; on the evening of the 7th it rises at 19:09 at Crisfield, 98 per cent lit.

Sizes, at about 38 px to the metre at the woman. The rim of the tray lies at her waist; its end is 18 rows deep for 1.2 m seen at a slant, and 46 px of its 2.4 m are in view; the board above the water shows two rows. The crab is 13 px from point to point where life would show 3 or 4 (9 cm), so nearly four times too large, or nobody would see what happens; the new one 15 px, which is the measured step of 3.5 to 4 inches. The moon is 9 px where it would be under one.

Where it departs from them. What takes a quarter of an hour takes two seconds. The pipes and drains of a real shed are left out, and so are the other crabs of a full tank. Nobody touches the soft crab.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'soft-shell-night'
FRAMES, SPEED = 48, 200
META = {"title": "A New Coat", "category": "nature",
        "description": "One lamp in a wooden shed over the Chesapeake, a full moon in the doorway, and somebody on the night watch with a mug in her hand. In the shallow tank a blue crab backs out of its own shell, a little with every push, and she leans closer each time and forgets to drink. Then it is out and sits beside its old coat, one size larger, and both of them take a long drink. The next crab sidles up to the empty shell as if it were company, until the shell is lifted away and it is that crab's turn. "
                       "#maryland #chesapeake #bluecrab #night #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'md_shedlamp': pk.make_ramp(['#0C1220', '#2A2224', '#5E4030', '#A87840', '#ECC070', '#FFF6CC']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_moonwood': pk.make_ramp(['#0A1430', '#14284C', '#28486A', '#527C90', '#98BCBC', '#E4F2E4']),
    'md_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_islandlake': pk.make_ramp(['#10386C', '#2464A0', '#4A96C4', '#88C2D6', '#C6E4E2', '#FAFEF4']),
    'md_lagoon': pk.make_ramp(['#1A4460', '#2E6E84', '#5E9EA4', '#A0C4B8', '#DCDCC0', '#FCF2D6']),
    'md_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'md_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'md_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'md_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
})
# drawn in quarter steps
FINE = ('md_shedlamp', 'md_moonwood', 'md_lagoon', 'md_ice',)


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


# ---- the plan, in the rows of the face version; the art version lifts all of it and shows more of what is under the tank
LIFT = {False: 0, True: 8}
START = 20                                                                   # the loop is shown from here on: the crab is out and sits beside its old shell
DOOR = 47                                                                    # the first column of the open doorway
HORIZON = 32
MOON = {False: (56, 19, 4.4), True: (56, 23, 4.4)}
RIM, WATER, NEAR = 44, 47, 61                                                # the far rim of the tank, the first and the last row of its water


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r, r2=None):
    """The pixels within r of the line from a to b (r2: at its far end)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r + ((r if r2 is None else r2) - r) * t


# ---- the shed: boards, one lamp on a hook, the doorway with the moon and its road over the water
def shed(T, p, art):
    up = LIFT[art]
    y = YY + up
    cx, cy = LAMP_AT[art]
    d = np.hypot((XX - cx) / (1.5 if art else 1), y - cy)
    if art:
        wall = np.interp(y, (8, 16, 40, 46), (3.6, 4.5, 4.8, 4.5)) + .6 * (d < 24) + .6 * (d < 13)
    else:
        wall = np.interp(y, (0, 12, 25, 37, 46), (2.9, 3.1, 3.5, 4.3, 4.6)) + .7 * (d < 13) * (y > 25) + .7 * (d < 8)
    wall = wall - .5 * ((y % 7 == 3) & ~(art & (np.abs(XX - cx) < 3) & (y < cy)))    # the joints between the boards
    T.put(YY < 64, 'md_shedlamp', whole(wall, 4))
    # the doorway
    top = 5 + 5 * art
    mx, my, r = MOON[art]
    sky = (XX >= DOOR) & (y >= top) & (y < HORIZON)
    m = np.hypot(XX - mx, y - my)
    T.put(sky, 'md_moonwood', whole(np.interp(y, (5, 20, 34), (2.4, 3.6, 5.0)) + .8 * (m < 7) + .5 * (m < 10), 4))
    T.put(sky & (m <= r), 'md_moonwood', 9.8)
    T.put(sky & (m <= r) & (np.hypot(XX - mx - 1.5, y - my + 1.5) > r), 'md_moonwood', 8.8)
    sea = (XX >= DOOR) & (y >= HORIZON) & (y < RIM)
    k = y - HORIZON
    T.put(sea, 'md_moonwood', whole(np.interp(k, (0, 10), (4.4, 3.4)), 4))
    T.put(sea & (k == 0), 'md_moonwood', 2.0)                                # the far marsh, a thread
    for row, x, w in ROAD[p // 4 % 2]:
        T.put(sea & (k == row) & (XX >= x) & (XX < x + w), 'md_moonwood', 8.4 if w > 2 else 7.0)
    deck = (XX >= DOOR) & (y >= RIM - 3) & (y < RIM)                         # the walk outside, two boards of it in the lamplight
    T.put(deck, 'md_shedlamp', np.where(y == RIM - 3, 5.4, np.where(XX < 56, 4.2, 3.4)))
    # the frame: jamb and lintel, the edge toward the lamp lit
    T.put((XX >= DOOR - 2) & (XX < DOOR) & (y >= top - 2) & (y < RIM), 'md_shedlamp', np.where(XX == DOOR - 2, 5.8, 2.2))
    T.put((XX >= DOOR - 2) & (y >= top - 2) & (y < top), 'md_shedlamp', np.where(y == top - 2, 5.0, 2.0))


#       the moon's road over the water: rows below the horizon, first column, length; two states, slowly by turns
ROAD = (((1, 55, 2), (3, 53, 5), (5, 57, 3), (7, 51, 5), (7, 58, 4)), ((1, 56, 2), (3, 54, 4), (5, 56, 5), (7, 52, 3), (7, 57, 4)))
LAMP_AT = {False: (41, 37), True: (33, 23)}
LAMP = ['.hhh.', '.kkk.', 'kkkkk', '.wWw.', '.wWw.', '.wWw.', 'kkkkk']


def lamp(T, art):
    x, y = LAMP_AT[art]
    y -= LIFT[art]
    if art:
        T.put((XX == x) & (YY < y - 2), 'md_shedlamp', 2.6)                    # its cord
    else:
        T.put((YY == y - 4) & (XX >= x) & (XX < DOOR - 2), 'md_steel', 2.6)    # its hook on the jamb
    T.sprite(LAMP, x - 2, y + 3, {'h': ('md_steel', 3.0), 'k': ('md_steel', 1.6), 'w': ('md_shedlamp', 9.0), 'W': ('md_shedlamp', 10)})


#       light on the water: first column, row, length; two states, slowly by turns
RIPPLE = (((20, 60, 4), (47, 60, 5), (58, 59, 4), (22, 50, 2), (43, 48, 3)), ((21, 60, 3), (46, 60, 4), (57, 59, 5), (22, 50, 3), (43, 48, 2)))


# ---- the tank: a shallow wooden tray seen a little from above, open to the right
def side(y):
    """The column where the tank's left end stands at row y."""
    return np.round(np.interp(y, (RIM, NEAR + 1), (20, 16)))


def tank(T, p, art):
    up = LIFT[art]
    y = YY + up
    x0 = side(y)
    T.put((y >= RIM) & (y <= NEAR + 1) & (XX >= x0), WOOD, 6.4)
    T.put((y == RIM) & (XX >= x0), WOOD, 7.6)
    T.put((y > RIM) & (y < WATER) & (XX >= x0 + 2), WOOD, 3.6)
    wet = (y >= WATER) & (y <= NEAR) & (XX >= x0 + 2)
    lit = np.hypot((XX - 40) / 1.9, (y - 53) * 1.2)
    T.put(wet, POOL, whole(np.interp(lit, (0, 5, 9, 14), (5.4, 5.0, 4.5, 4.0)), 2))
    T.put(wet & (y == WATER), POOL, 3.8)
    for x, row, w in RIPPLE[p // 4 % 2]:
        T.put(wet & (y == row) & (XX >= x) & (XX < x + w), POOL, 7.4)
    T.put((y == NEAR + 1) & (XX >= x0), WOOD, 7.8)
    front = (y >= NEAR + 2) & (XX >= 16)
    T.put(front & (y <= NEAR + 5), WOOD, np.where(y == NEAR + 5, 3.0, 4.6))
    T.put(front & (y > NEAR + 5), 'md_shedlamp', np.where(y < NEAR + 8, 1.4, 2.6))
    for x in (20, 52):                                                       # its legs
        T.put((y > NEAR + 5) & (XX >= x) & (XX <= x + 2), WOOD, np.where(XX == x, 4.6, 3.4))


WOOD, POOL = 'md_haywood', 'md_lagoon'

# ---- the crabs, seen from above with the claws at the top: a wide flat shell with a point at each side
CRAB = {'hard': ['.b.b.........b.b.', '.bbB.........Bbb.', '..bBb.......bBb..', '...bb.ooooo.bb...', '....booOOOoob....', '..sooOOOOOOOoos..', 'llsOOOOOOOOOOOsll', '..l.oOOOOOOOo.l..', '.lll..ooooo..lll.', '.l..pp.....pp..l.'],
        'big': ['.b.bb.........bb.b.', '.bbBB.........BBbb.', '..bBBb.......bBBb..', '...bbb.ooooo.bbb...', '....bbooOOOoobb....', '..soooOOOOOOOooos..', 'llsOOOOOOOOOOOOOsll', '..l.oOOOOOOOOOo.l..', '.lll..ooOOOoo..lll.', '.l..ppp.....ppp..l.', '....pp.......pp....']}
HUES = {'hard': {'o': ('md_mosswool', 1.6), 'O': ('md_mosswool', 2.8), 's': ('md_mosswool', 1.6), 'b': ('md_islandlake', 2.0), 'B': ('md_islandlake', 3.6), 'l': ('md_islandlake', 1.6), 'p': ('md_islandlake', 2.4)},
        'soft': {'o': ('md_mosswool', 2.8), 'O': ('md_mosswool', 4.4), 's': ('md_mosswool', 2.8), 'b': ('md_islandlake', 3.0), 'B': ('md_islandlake', 5.0), 'l': ('md_islandlake', 2.6), 'p': ('md_islandlake', 3.6)},
        'split': {'o': ('md_mosswool', 2.4), 'O': ('md_mosswool', 4.0), 's': ('md_mosswool', 2.4), 'b': ('md_islandlake', 2.4), 'B': ('md_islandlake', 4.2), 'l': ('md_islandlake', 2.0), 'p': ('md_islandlake', 2.8)},
        'thin': {'o': ('md_marshstraw', 3.6), 'O': ('md_marshstraw', 6.0), 's': ('md_marshstraw', 3.6), 'b': ('md_ice', 2.4), 'B': ('md_ice', 6.0), 'l': ('md_ice', 2.4), 'p': ('md_ice', 3.0)},
        'shell': {'o': ('md_marshstraw', 5.0), 'O': ('md_marshstraw', 8.4), 's': ('md_marshstraw', 5.0), 'b': ('md_ice', 6.4), 'B': ('md_ice', 9.0), 'l': ('md_ice', 6.4), 'p': ('md_ice', 7.4)}}
BASKET = 55                                                                  # the row of the basket's rim
#        the old shell grows paler as it empties: first pose, its colours
EMPTY = {0: 'hard', 5: 'split', 6: 'thin', 8: 'shell'}
SPOT = 35                                                                    # the middle of the place in the light
#        first pose: how far the crab has backed out (rows); None before and after
OUT = {0: None, 6: 2, 8: 3, 10: 4, 12: 5, 14: None}
#        the soft crab once it is out: column of its middle, rows below its old place, sprite
SOFT = {0: None, 14: (41, 5, 'hard'), 15: (47, 4, 'hard'), 16: (53, 2, 'hard'), 20: (54, 3, 'big'), 22: (59, 3, 'big'), 23: (66, 4, 'big'), 24: None}
#        the next one: column of its middle
NEXT = {0: 54, 1: 50, 2: 45, 3: 40, 4: None, 26: 66, 27: 61, 28: 57, 29: 54}
#        the empty shell: 'lie', or where the hand has it
SHELL = {0: (17, 47), 1: (9, 52), 2: (8, 57), 3: None, 4: 'lie', 31: (27, 48)}


def crab(T, art, x, dy, form, hue, below=None):
    """One crab or shell with its middle in column x, dy rows below the first place; below: only the part under that row, the rest is still inside the shell."""
    rows = CRAB[form]
    S = Tones()
    on = S.sprite(rows, x - len(rows[0]) // 2, WATER + 9 + dy - LIFT[art], HUES[hue])
    if below is not None:
        on &= YY > below
    wet = T.name == T.index(POOL)
    T.lift(shifted(on, 0, 1) & ~on & wet, -1.4)
    for i, n in enumerate(S.names):
        q = on & (S.name == i)
        T.put(q, n, S.step)


def crabs(T, p, art):
    s, o, n = at_pose(SOFT, p), at_pose(OUT, p), at_pose(NEXT, p)
    if o is not None:
        crab(T, art, SPOT, o, 'hard', 'soft', WATER + 7 - LIFT[art] if o < 5 else None)
    if at_pose(SHELL, p) == 'lie':
        crab(T, art, SPOT, 0, 'hard', EMPTY[max(q for q in EMPTY if q <= p)])
    if n is not None:
        crab(T, art, n, 0, 'hard', 'hard')
    if s is not None:
        crab(T, art, s[0], s[1], s[2], 'soft')


# ---- the woman: profile to the right; the shoulder's place says how far she leans
C = {'g': ('md_steel', 5.4), 'G': ('md_steel', 6.4), 'c': ('md_steel', 7.8), 'k': ('md_steel', 6.6), 'h': ('md_hair', 3.4), 's': ('md_skinolive', 5.4), 'n': ('md_skinolive', 4.8), 'm': ('md_skinolive', 4.2), 'e': ('md_hair', .4),
     'j': ('md_cloth_green', 3.2), 'J': ('md_cloth_green', 4.6), 'd': ('md_cloth_green', 1.4), 'f': ('md_cloth_green', 2.8), 'a': ('md_orange', 4.8), 'A': ('md_orange', 3.2),
     'v': ('md_islandlake', 2.0), 'V': ('md_islandlake', 3.6), 'w': ('md_ice', 8.6)}
HEAD = ['...kk....', '..gkkGG..', '.gggGGG..', '.gggGGGG.', '.kckckck.', '.hhsssss.', 'hhhssess.', 'hhsssssss', '.hhssmm..', '..hssss..', '...nnn...']
#        first pose: lean 0 to 3
LEAN = {0: 0, 7: 1, 9: 2, 11: 3, 16: 2, 17: 1, 18: 0, 28: 1, 29: 2, 31: 1}
#        shoulder's column and row, the head's first column and its last row
POSE = ((12, 42.4, 9, 40), (15, 43, 13, 41), (18, 44, 17, 42), (20, 45.2, 20, 44))
#        the enamel mug, its handle away from her: upright, and tilted with the rim at the corner of her mouth
CUP = {False: ['wwww..', 'vvvVv.', 'vvvV.v', 'vvvVv.'], True: ['..ww...', 'wwvVvv.', '.vvvV.v', '.vvvVv.', '..vv...']}
#        first pose: the mug: 'mouth', 'half' or 'down' on the rim
MUG = {0: 'down', 3: 'half', 4: 'mouth', 5: 'half', 19: 'mouth', 23: 'half', 24: 'down'}
HAND = {0: 'shell', 3: 'rim', 28: 'over', 29: 'down', 30: 'grip', 31: 'shell'}
HIP = (8, 59)
BONE = 6.4
ARMS = []


def joint(a, c, bone, side_):
    """The elbow between shoulder a and wrist c for two bones of one length; side_ 1: to the right of or below the line, -1 the other."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the wrist at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = side_ * float(np.sqrt(max(0, bone ** 2 - d * d / 4)))
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def basket(T, art):
    up = LIFT[art]
    y = YY + up
    k = y - BASKET
    on = (k >= 0) & (XX >= k // 6) & (XX <= 15 - k // 6)
    T.put(on & (k < 9), 'md_darkwood', np.where(XX % 4 == 1, 3.6, 4.8) - .4 * (XX < 4))
    T.put(((k == 4) | (k == 7)) & on, 'md_darkwood', 5.8)
    T.put((k >= 0) & (k <= 1) & (XX >= 0) & (XX <= 15), 'md_darkwood', np.where(k == 0, 7.0, 3.0))
    T.put((k >= 9) & (XX <= 15), 'md_shedlamp', np.where(k == 9, 5.2, np.where(k == 13, 2.4, 3.8)))


def woman(T, p, art):
    up = LIFT[art]
    sx, sy, hx, hy = POSE[at_pose(LEAN, p)]
    M = Tones()
    # the far arm with the mug: at the mouth, forgotten below the chin, or stood on the rim with the hand round it
    mug = at_pose(MUG, p)
    mx, my = {'mouth': (hx + 7, hy - 2), 'half': (hx + 10 + (hx > 17), hy - (hx < 18)), 'down': (28, 40)}[mug]
    a, c = (sx + 2.4, sy + 1), (mx - .4, my + 3) if mug == 'mouth' else (mx - 1.4, my + 2)
    b = joint(a, c, BONE, 1)
    ARMS.append(('far', p, a, b, c))
    M.put(along(a, b, 1.5, 1.4) | along(b, c, 1.4, 1.1), *C['f'])
    # the trunk: a jumper, over it the bib and its strap
    ux, uy = sx - HIP[0], sy - HIP[1]
    long_ = float(np.hypot(ux, uy))
    v = ((XX - HIP[0]) * ux + (YY - HIP[1]) * uy) / long_                      # along the back, from the hip to the shoulder
    u = (-(XX - HIP[0]) * uy + (YY - HIP[1]) * ux) / long_                     # across it, the chest in front
    trunk = along(HIP, (sx, sy + .6), 4.8, 3.6) | box(3, HIP[1], 12, 63 + up)
    M.put(trunk, *C['j'])
    M.put(trunk & ((v < 7) | ((v < 13.5) & (u > -.4)) | ((np.abs(u - .6) < 1.1) & (v >= 13.5) & (YY > sy))), *C['a'])
    M.put(trunk & (u < -3.4) & (v < 7), *C['A'])
    M.sprite(HEAD, hx, hy, C)
    M.sprite(['JJJJ', 'jjJJj'], hx + 2, hy + 1, C)                            # the collar
    if mug == 'mouth':
        M.dot(mx, my, *C['m'])                                                # her lips on the rim
    M.sprite(CUP[mug == 'mouth'], mx, my + (4 if mug == 'mouth' else 3), C)
    M.sprite(['.ss', 'sss'], mx - (1 if mug == 'mouth' else 2), my + (3 if mug == 'mouth' else 2), C)
    # the near arm: on the rim, or fetching the shell
    h, shell = at_pose(HAND, p), at_pose(SHELL, p)
    a = (sx - 1.4, sy + 1)
    c = {'rim': (17, 51 if sx < 17 else 55), 'over': (22, 48), 'down': (24, 48), 'grip': (27, 50)}.get(h) or (max(shell[0] - 2, 8), min(shell[1] - 1, 55))
    b = joint(a, c, BONE, 1)
    ARMS.append(('near', p, a, b, c))
    on = along(a, b, 1.8, 1.5) | along(b, c, 1.5, 1.2)
    cloth = M.isa('md_cloth_green', 'md_orange')
    M.put((shifted(on, 0, 1) | shifted(on, 1, 0)) & ~on & cloth, *C['d'])
    M.put(on, *C['J'])
    if h == 'shell' and shell:                                               # the shell in front of the sleeve, the hand on its edge
        S = Tones()
        S.sprite(CRAB['hard'], shell[0] - 8, shell[1] + 5, HUES['shell'])
        for i, n in enumerate(S.names):
            M.put((S.name == i) & ((YY < BASKET) | (shell[0] > 9)), n, S.step)
    M.sprite(['sss', 'sss'], int(round(c[0])) - 1, int(round(c[1])) + 1, C)
    ys, xs = np.nonzero(M.step >= 0)
    for y, x in zip(ys, xs):
        T.dot(x, y - up, M.names[M.name[y, x]], M.step[y, x])


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    shed(T, p, art)
    lamp(T, art)
    tank(T, p, art)
    crabs(T, p, art)
    woman(T, p, art)
    basket(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the crab in its new coat')


if __name__ == '__main__':
    skies = {'the wall of the shed': [(y, pk.shade('md_shedlamp', s)) for y, s in ((0, 2.9), (24, 3.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
