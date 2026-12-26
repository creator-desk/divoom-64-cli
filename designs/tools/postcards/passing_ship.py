"""passing-ship: a gardener sets tomatoes beside the canal while the wall of an enormous ship slides by behind the hedge and takes the sun with it for a moment; one of the Delaware series, for 29 May 2028, on a 64x64 LED panel.

The picture. A small garden beside the canal at St. Georges. The corner of a white clapboard house at the left, a clothes line from it to a plain pole at the right with a coral towel, a pair of trousers, a striped tea cloth and a violet shirt hung by its hem. Behind the washing a clipped hedge with one gap, through which the canal shows. In the dark bed in front kneels a man of sixty on a teal mat, grey curls, dark brown skin, a straw hat with a dark band, a mustard shirt with rolled sleeves, dark green trousers. Before him the smallest of the tomato plants beside its stake, then two bigger ones, a tray of seedlings and a zinc watering can.

The story (48 frames at 200 ms; the ship moves on every frame, everybody else on a three-frame beat of 32 poses). He presses the soil round the smallest plant, which hangs its head in the sun. The bow comes in at the right, and with it the edge of a shadow walks over the can, the bed, the washing and him (frames 0 to 18). He lays the trowel down and, without looking up, holds out a palm for rain (13). Nothing falls. He looks up (18), and up. A long steel side goes by, with a rail and somebody very small at it, who waves (21); he waves back (25 to 33). The white deck house passes, then the stern, and the light comes back over the garden the way the shadow came (24 to 46): a glint on the can (36), one warm spot on the crown of his hat (40). The little plant has lifted its head in the shade and stands up straight. He sees it (37), touches it (40), and takes up the trowel again.

How the loop closes. The plant recovers because the sun was away, so it droops again when the sun is back (43 to 47), and by then the next ship is at the edge of the picture. He never learns which of the two of them did it.

The ship. Her stem, slanting back to the water in one curve, is the first thing to be seen of her, and the stern with the deck house the last. Between them a plain sea-green side: two level plate lines that run her whole length, no upright seams (staggered ones turned her into masonry), one evenly spaced row of portholes from the bow to the deck house, plating that darkens in two steps towards the water where the side curves under, one pale line and red paint. No name, number, flag or mark. She moves 8 px in three frames and not one or two a frame: her length and the width of the picture have both to go by in 48 frames, and at 2 px a frame either the bow or the stern would never be seen. Posts and portholes move with her and stand 8 px apart, the way she goes in three frames, so they are never taken for things that stand still or run backwards.

The shade. It is laid on the finished colours as one cool factor, so that every thing keeps its hue; the edge is soft and a few columns wide, and whatever stands upright is taken in one piece by the row it stands on. While she covers most of the sky the shade deepens a little more, slowly.

The face. The forenoon sky stands behind the light text pair. Garden and washing lie lower than in the art version and the hedge is cut lower still, so that her deck clears the washing with the rail at row 29; in the art version she towers to row 7, her deck house to row 1. Only the house wall at columns 0 to 9 changes beside the clock, from sun to shade and back; nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. National Oceanic and Atmospheric Administration, United States Coast Pilot 3: the canal is at sea level, its channel 35 feet deep and 400 feet wide, and ships must go slowly enough that their wash does no harm on the banks. The same agency's incident pages on a car carrier: 190 m long, 32 m wide, 31 m from keel to upper deck, which leaves a side of about 22 m above the water. Society of Architectural Historians, Archipedia: the widenings of the last century took the lower part of St. Georges, so what is left stands near the bank. University of Delaware Cooperative Extension: tomatoes are set out from about mid-May, eight weeks from seed, and staked or caged; young plants wilt when they lose more water in full sun than their roots take up. Cornell University: plant on a cloudy day or in the evening, so that they can recover out of the strong sun. The sun's height was computed: on that day a side of 22 m throws a shadow of about 60 m when the sun stands at 19 degrees, at half past seven in the morning, and of 30 m at nine.

Sizes. The garden about 15 px to the metre: the gardener on his heels is 21 rows with his hat, the stakes 60 cm, the can 7 rows. Her side, further off, about 1.3 px to the metre: 29 rows from the water to the deck.

Where it departs from them. She is drawn 74 px long, a little under a third of her length at that scale, or she would take four loops to pass; and faster than a ship goes in the canal. The sailor and the portholes are twice too large, or nobody would see them. A shadow that reaches across the bank into a garden needs a low sun, early or late, and here the sky is that of a forenoon. A drooping plant takes some hours to stand up again, not five seconds. How far the nearest garden lies from the water was not found.

Set here: the shade as a mask on the finished frames (`shade`, `DEEP`) with a map of standing rows (`foot`); a ship as one function of her stem's column (`bow`). All ramps are carried over or were set by the series' opener.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'passing-ship'
FRAMES, SPEED = 48, 200
META = {"title": "Passing Ship", "category": "creative",
        "description": "A small garden beside the canal at St. Georges, Delaware, on the first of June. Washing on the line, a row of young tomatoes, and a gardener on his knees beside the smallest one, which hangs its head in the sun. Then the wall of an enormous ship slides by behind the hedge and everything goes cool and dim. He holds out a hand for rain. He looks up, and up. Somebody very small waves from the rail, he waves back, and when the sun returns the little plant is standing up straight. "
                       "#delaware #canal #ship #garden #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_shipside': pk.make_ramp(['#0C2428', '#1E4A4C', '#3E7672', '#78A69A', '#B6D0C2', '#ECF4EA']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'dl_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'dl_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'dl_rosehedge': pk.make_ramp(['#0C222E', '#18403C', '#306449', '#67925C', '#ACC484', '#EAF0C8']),
    'dl_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_soundwater': pk.make_ramp(['#123A5C', '#1C6486', '#3E92AA', '#80BEC6', '#BEE0D8', '#F2FAEE']),
    'dl_seedling': pk.make_ramp(['#12302E', '#24563E', '#488246', '#84AE58', '#C4D484', '#F2F6C8']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_rustsail': pk.make_ramp(['#2C1222', '#60281E', '#9A4A28', '#C87C48', '#E8B480', '#FCE8C6']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'dl_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'dl_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'dl_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'dl_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'dl_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'dl_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
})
# drawn in quarter steps
FINE = ('dl_fountainnoon',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. All rows below are those of the art version; DOWN: rows the garden lies lower on the face, where the sky belongs to the clock
DOWN = {False: 5, True: 0}
BANK = {False: 8, True: 0}                 # the same for the far bank, the hedge's top and the ship's waterline: on the face the hedge is lower, so that more of her shows
LAWN, FOOT = 44, 57                      # the row in which the hedge meets the lawn; the row the gardener kneels on
HEDGE = 36                               # the clipped top of the hedge
GAP = (47, 53)                           # columns of the gap in it, through which the canal shows
SKY = {False: ((0, 0), (12, 0), (25, .2), (31, 2.2), (37, 4.0), (43, 5.0)), True: ((0, 1.0), (10, 1.8), (22, 3.4), (30, 4.8), (36, 5.8))}

# ---- the ship, from right to left at 8 px in three frames, on every frame
SHIP = 'dl_shipside'
LONG = 74                                # her length in the picture
DECK = {False: 31, True: 10}              # the row of her deck
PAINT = 32                               # the row of the light line; under it the red paint down to the water
WATER = 39                               # the row of her waterline


def bow(k):
    """The column of her stem at the deck in frame k."""
    return 62 - int(round(8 * k / 3))


def ship(T, k, art):
    d, top = BANK[art], DECK[art]
    b, low = bow(k), WATER + d
    x = XX - b                                                              # columns behind the stem
    rake = 9 * ((YY - top) / (low - top)).clip(0, 1) ** .7                  # the stem falls back in one curve to the water
    counter = LONG - 1 - 5 * ((YY - top - 12) / (low - top - 12)).clip(0, 1) ** 1.5
    hull = (YY >= top) & (YY <= low) & (x >= rake) & (x <= counter)
    fore = (YY >= top - 2) & (YY < top) & (x >= 0) & (x <= 13)              # the forecastle, two rows higher
    T.put(hull | fore, SHIP, 3.0)
    T.lift(hull & (x - rake < 2.5), .5)                                     # what light there is runs down the stem
    down = (YY - top) / (PAINT + d - top)                                   # 0 at the deck, 1 at the paint line
    T.lift(hull & (down > .4), -.5)                                         # the side curves under and takes less light
    T.lift(hull & (down > .75), -.5)
    for part in (.4, .75):                                                  # two level plate lines, the whole length of her
        T.lift(hull & (YY == top + np.ceil(part * (PAINT + d - top))), -.5)
    T.lift((hull | fore) & ((YY == top) & (x > 13) | (YY == top - 2)), 2.0)
    # a line of light paint, and the red under it
    T.put(hull & (YY >= PAINT + d), 'dl_rustsail', 2.6)
    T.put(hull & (YY == PAINT + d), SHIP, 6.4)
    # the rail with its small posts
    rail, high = (x > 13) & (x < LONG - 16), 3 if art else 2
    T.put(rail & (YY == top - high), SHIP, 4.4)
    T.put(rail & (YY > top - high) & (YY < top) & (x > 20) & (x % 8 == 2) & (np.abs(x - MATE - 1) > 9), SHIP, 4.4)
    T.sprite(SAILOR[at_pose(HAIL, k)], b + MATE, top - 1, CREW)
    # one row of portholes from the bow to the deck house
    for a in range(16, LONG - 17, 8):
        T.put((x >= a) & (x <= a + 1) & (YY >= top + 2 + art) & (YY <= top + 3 + art), SHIP, .6)
    house(T, x, top, art)


# somebody at her rail, about two metres tall in the picture's scale: standing, and waving
MATE = 49                                                                # columns behind the stem
CREW = {'h': ('dl_hair', 1.0), 's': ('dl_skinwheat', 5.6), 'o': ('dl_tangerine', 5.4)}
SAILOR = {'stand': ['.s.', 'oo.', 'oo.'], 'wave': ['.ss', 'ooo', 'oo.'], 'high': ['ss.', 'ooo', 'oo.']}
HAIL = {0: 'stand', 21: 'wave', 24: 'stand', 27: 'wave', 30: 'stand', 33: 'wave', 36: 'stand'}


def house(T, x, top, art):
    """The white deck house right aft with its row of windows, and the funnel."""
    a, high, low = LONG - 15, 9 if art else 3, 0 if art else 4
    wall = (x >= a) & (x <= a + 11) & (YY >= top - high) & (YY < top + low)
    if art:
        wall &= (YY < top - high + 4) | (x > a + 1)                         # the bridge stands out over the decks below it
    T.put(wall, 'dl_fencewhite', 5.6)
    T.put(wall & (YY == top - high), 'dl_fencewhite', 6.8)
    T.put((x > a) & (x < a + 11) & ((YY == top - high + 1) | (YY == top - high + 2) & art), SHIP, 1.0)      # the bridge has one long window
    if art:
        T.put(wall & (YY == top - high + 4), 'dl_fencewhite', 4.2)
        T.put((x >= a + 3) & (x <= a + 9) & (YY == top - 2), SHIP, 1.6)


# ---- the garden
def beyond(T, art):
    """Sky, two thin clouds, the trees on the other bank and the canal."""
    d = BANK[art]
    T.put(YY < WATER + d + 4, 'dl_fountainnoon', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:
        for y, x0, x1 in ((13, 38, 52), (14, 33, 58), (21, 12, 24), (22, 10, 31)):
            T.lift((YY == y) & (XX >= x0) & (XX <= x1), 1.0)
    top = 33 + d - np.round(1.8 * vn(XX / 5.0, 0 * XX, 1.0, 8))
    T.put((YY >= top) & (YY < 38 + d), 'dl_rosehedge', 5.0)
    T.put((YY >= 38 + d) & (YY < LAWN + DOWN[art]), 'dl_soundwater', whole(4.0 + 1.0 * (vn(XX / 3.0, YY, 1.0, 6) > .6), 2))


def garden(T, k, art):
    d = DOWN[art]
    gap = (XX >= GAP[0]) & (XX <= GAP[1])
    if 30 <= k < 45:                                                        # her wake, seen through the gap
        T.put(gap & (YY >= WATER + BANK[art]) & (YY < LAWN + d) & ((XX + 3 * YY + k // 3) % 5 < 2) & (XX > bow(k) + LONG - 5), 'dl_soundwater', 7.4)
    T.put((YY >= HEDGE + BANK[art]) & (YY < LAWN + d) & ~gap, 'dl_seedling', whole(3.0 + 1.0 * (vn(XX / 1.8, YY / 1.4, 1.0, 21) > .6) - .8 * (LAWN + d - YY < 3), 2))
    T.put((YY == HEDGE + BANK[art]) & ~gap, 'dl_seedling', 5.4)
    T.put((YY >= LAWN + d), 'dl_youngleaf', whole(4.0 + .8 * (vn(XX / 4.0, YY / 1.1, 1.0, 4) > .55), 2))
    T.put((YY == LAWN + d) & ~gap, 'dl_youngleaf', 2.0)
    bed = (YY >= 49 + d) & (YY <= 61 + d)
    T.put(bed, 'dl_earth', whole(4.6 + .6 * (vn(XX / 2.0, YY / 1.2, 1.0, 13) > .6), 2))
    T.put(bed & (((XX - 28) / 9) ** 2 + ((YY - 57 - d) / 5) ** 2 < 1), 'dl_earth', 3.0)                       # dark where he has just watered
    T.put(bed & (YY == 49 + d), 'dl_earth', 3.2)


def cottage(T, art):
    """The corner of the house at the left edge: clapboards, a corner board, a window."""
    d = DOWN[art]
    foot = 47 + d
    T.put((XX <= 8) & (YY < foot), 'dl_fencewhite', np.where(YY % 3 == 0, 5.0, 5.8))
    T.put((XX == 9) & (YY < foot), 'dl_fencewhite', 7.0)
    T.put(box(0, 14, 5, 25), 'dl_fencewhite', 8.2)
    T.put(box(0, 15, 4, 24), 'dl_steel', 2.6)
    T.put(box(0, 26, 6, 26), 'dl_fencewhite', 8.6)
    T.put((XX <= 9) & (YY >= foot) & (YY <= foot + 2), 'dl_greystone', 4.0)


# ---- the washing: pieces on the line, each (first column, rows, legend)
CLOTH = {'t': ('dl_coral', 6.4), 'T': ('dl_coral', 5.4), 'j': ('dl_denim', 3.6), 'J': ('dl_denim', 2.8), 'w': ('dl_cloth_white', 7.6), 'W': ('dl_cloth_white', 6.8), 'e': ('dl_cloth_teal', 5.0),
         'v': ('dl_violetshade', 6.4), 'V': ('dl_violetshade', 5.4), 'l': ('dl_cloth_yellow', 7.0), 'L': ('dl_cloth_yellow', 6.0), 'p': ('dl_honeywood', 5.0)}
PIECES = ((29, ['ttttttT'] * 2 + ['TTTTTTT'] + ['ttttttT'] * 5),
          (38, ['jjjjjJ', 'jjjjjJ', 'jjjjjJ', 'jj.jjJ', 'jj.jjJ', 'jj.jjJ', 'jj.jjJ', 'jj.jjJ', 'JJ.JJJ']),
          (46, ['wewweW'] * 6),
          (53, ['vvv.vvV', 'vvvvvvV', 'vVvvvVV', '.vvvvV.', '.vvvvV.', '.vvvvV.', '.vvvVV.']))
ENDS = (9, 62)                                                            # the hook on the house and the pole


def rope(x):
    """The row of the line in a column."""
    u = (x - ENDS[0]) / (ENDS[1] - ENDS[0])
    return np.round(25 + 12 * u * (1 - u))


SWING = {0: 0, 4: 1, 6: 2, 10: 2, 12: 1, 14: 2, 20: 1, 22: 2, 24: 1, 27: 0, 28: -1, 30: 0}


def washing(T, k, art):
    """Her wind draws the washing after her, one piece after the other from the right."""
    d = DOWN[art] if art else 9                                              # on the face a little lower, clear of her rail
    T.put(box(ENDS[1], 24 + d, ENDS[1], 47 + DOWN[art]), 'dl_honeywood', 4.0)
    T.dot(ENDS[1] + 1, 23 + d, 'dl_honeywood', 4.0)
    for x in range(ENDS[0] + 1, ENDS[1]):
        T.dot(x, rope(x) + d, 'dl_cloth_white', 6.0)
    for i, (x0, rows) in enumerate(PIECES):
        s = at_pose(SWING, max(0, beat(k) - 2 - (3 - i)))
        for j, row in enumerate(rows):
            for a, ch in enumerate(row):
                if ch != '.':
                    T.dot(x0 + a - round(s * j / (len(rows) - 1)), rope(x0 + a) + 1 + j + d, *CLOTH[ch])
        for a in (0, 5):
            T.dot(x0 + a, rope(x0 + a) + d, *CLOTH['p'])


# ---- tomato plants of early June: a stake each, a few leaves, here and there a yellow flower
VINE = {'k': ('dl_bridgeboards', 6.0), 'm': ('dl_youngleaf', 2.0), 'l': ('dl_youngleaf', 4.0), 'g': ('dl_youngleaf', 5.6), 'y': ('dl_cloth_yellow', 6.4), 'd': ('dl_youngleaf', .8)}
TALL = {'tall': ['...k....', '..gk.gg.', '.llkmll.', '..mkmm..', '.ggkml..', 'gllmmlgg', '.m.km.ll', '..lkll..', '...m....'],
        'wide': ['....k...', '.gg.k...', '.llmkgg.', '...mkll.', '.ylmmm..', 'ggl.kmgg', 'll.mkmll', '...lkl..', '....m...']}
BACK = ((38, 'wide'), (49, 'tall'))


def plant(T, how, x, foot):
    T.sprite(TALL[how], x, foot, VINE)


#        the smallest one: hanging its head in the sun, and up again in the shade
SMALL = 30
LEAF = {'down': ['..k.......', '..k.lgg...', '..k.l.lg..', '..kl...gg.', '..kl...lg.', '..kl..l.g.', '..kl......', '..kl......'],
        'half': ['..k..gg...', '..k.llgg..', '..kl...gg.', '..kl....g.', '.gkl......', 'g.kl......', '..kl......', '..kl......'],
        'near': ['..kgg.....', '..kll.gg..', '..kl.ll.g.', '.gkll.....', 'g.kl......', '..klgg....', '..kl......', '..kl......'],
        'up': ['....gg....', '..klg..gg.', '..kl.lll..', 'ggkll.....', '.lkl..g...', '..klll....', 'g.kl......', '.lkl......', '..kl......']}
DROOP = {0: 'down', 16: 'half', 22: 'near', 28: 'up', 43: 'near', 45: 'half', 47: 'down'}


def small(T, rows, foot):
    T.sprite(rows, SMALL - 2, foot, VINE)


# ---- the tray of seedlings and the watering can
WARE = {'z': ('dl_tin', 6.6), 'Z': ('dl_tin', 5.0), 'x': ('dl_tin', 3.4), 'w': ('dl_tin', 8.4), 'r': ('dl_clay', 5.0), 'R': ('dl_clay', 3.6), 'l': VINE['l'], 'm': VINE['m'], 'g': VINE['g']}
TRAY = ['......lg.', '.gl.g.ml.', '.ml.m.ml.', 'rrrrrrrrr', '.RRRRRRR.']
CAN = ['....xxx..', 'z..x...x.', '.z.zzzzxx', '..zwzzZ.x', '..zzzzZx.', '...zzzZ..', '...ZZZZ..']


def ware(T, k, art):
    d = DOWN[art]
    T.sprite(TRAY, 42, 59 + d - (not art), WARE)
    T.sprite(CAN, 55, 59 + d - (not art), WARE)
    if 36 <= k < 42:
        T.dot(58, 56 + d - (not art), 'dl_tin', 10)


# ---- the gardener, sixty, on both knees on a mat, facing right
SKIN = 'dl_skincoffee'
HE = {'y': ('dl_straw', 6.6), 'Y': ('dl_straw', 7.6), 'u': ('dl_straw', 5.2), 'k': ('dl_cedar', 1.6), 'c': ('dl_hair', 9.6), 'C': ('dl_hair', 9.0), 's': (SKIN, 5.0), 'S': (SKIN, 4.0), 'E': (SKIN, 4.2), 'e': ('dl_hair', 0), 'm': (SKIN, 4.0), 'b': (SKIN, 6.4),
      'M': ('dl_mustard', 5.4), 'n': ('dl_mustard', 4.4), 'L': ('dl_mustard', 6.4), 'g': ('dl_cedar', 4.6), 'G': ('dl_cedar', 3.4), 'h': ('dl_cedar', 3.0), 'q': ('dl_cedar', 1.4), 'o': ('dl_dog', 5.2), 'O': ('dl_dog', 2.0)}
HAT = ['...yyyu...', '..yyyyyu..', '..kkkkkk..', 'uyyyyyyyyY']
BACKHAT = ['..yyyu....', '.yyyyyu...', '.kkkkkkyYY', 'uyyyyyyy..', 'u.........']
HEAD = {'level': ['cCcssss.', 'CcCsses.', 'cCEsssss', 'CcCssss.', '.cCsmms.', '..sssss.', '...SS...'],
        'up': ['.cCsbbb.', 'cCCssesb', '.cEssss.', 'cCcsmms.', '.cCssss.', '...sss..', '..SSS...', '..SS....']}
BODY = {'work': ['.........MM....',
                 '......LMMMMM..',
                 '....LMMMMMMM..',
                 '...LMMMMMMMn..',
                 '..LMMMMMMMn...',
                 '..MMMMMMMn....',
                 '..nMMMMnn.....',
                 '..gggggg......',
                 '.oGGGGGGgggg..',
                 'oOqqqqqqqqGGg.',
                 'oOOhhhhhhhhhh.'],
        'tall': ['...LMMM.......',
                 '..LMMMMM......',
                 '.LMMMMMMM.....',
                 '.LMMMMMMM.....',
                 '..LMMMMMM.....',
                 '..LMMMMMn.....',
                 '..nMMMMnn.....',
                 '..ggggggg.....',
                 '.oGGGGGGgggg..',
                 'oOqqqqqqqqGGg.',
                 'oOOhhhhhhhhhh.']}
#        body: head's column and the row of its neck over the soles, near shoulder
SHAPE = {'work': (6, 11, (8.0, -8.5)), 'tall': (1, 11, (5.6, -9.2))}
#        figure: body, head, near hand, far hand (None: hidden behind him)
POSE = {'press': ('work', 'level', (13.5, -3.5), (15.0, -2.6)), 'push': ('work', 'level', (13.5, -2.5), (15.0, -2.6)),
        'lay': ('work', 'level', (13.0, -2.0), None),
        'palm': ('tall', 'level', (11.4, -11.0), None), 'palmup': ('tall', 'up', (11.4, -11.0), None),
        'gaze': ('tall', 'up', (10.0, -3.8), None),
        'wave': ('tall', 'up', (10.6, -14.8), None), 'wave2': ('tall', 'up', (11.8, -13.8), None),
        'touch': ('work', 'level', (15.2, -4.8), None),
        'see': ('tall', 'level', (10.0, -3.8), None)}
ACT = {0: 'press', 1: 'push', 3: 'press', 5: 'push', 7: 'lay', 9: 'palm', 12: 'palmup', 14: 'gaze', 17: 'wave', 19: 'wave2', 21: 'wave', 23: 'gaze', 25: 'see', 27: 'touch', 29: 'lay', 30: 'press'}
HX = 11
BONE = 4.2


def elbow(s, h):
    """The elbow between shoulder s and hand h, both bones BONE long, below or behind the line. A hand out of reach stops the build."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    r = np.hypot(dx, dy)
    if not 3 <= r <= 2 * BONE:
        raise ValueError(f'hand {h} is {r:.2f} from the shoulder {s}, the arm is {2 * BONE:.1f} long')
    c = np.sqrt(BONE ** 2 - r * r / 4) / r
    return s[0] + dx / 2 - dy * c, s[1] + dy / 2 + dx * c


def limb(T, s, h, x, y, far=False, up=False):
    """An arm in a sleeve two pixels wide, its rolled edge lighter, and a hand wider than the wrist."""
    e = elbow(s, h)
    tone = HE['n'] if far else HE['L']
    path = [(s[0] + (e[0] - s[0]) * t, s[1] + (e[1] - s[1]) * t) for t in np.linspace(0, 1, 9)] + [(e[0] + (h[0] - e[0]) * t, e[1] + (h[1] - e[1]) * t) for t in np.linspace(0, .7, 8)]
    for a, b in path:                                                        # a darker line under it wherever it crosses the shirt
        for i in (0, 1):
            u, v = int(x + np.floor(a) + i), int(y + np.floor(b) + 1)
            if T.name[v, u] == T.index('dl_mustard'):
                T.dot(u, v, 'dl_mustard', 3.8)
    for a, b in path:
        for i in (0, 1):
            T.dot(x + np.floor(a) + i, y + np.floor(b), *tone)
    a, b = path[-1]
    for i in (0, 1):
        T.dot(x + np.floor(a) + i, y + np.floor(b), 'dl_mustard', 4.4 if far else 8.0)
    for t in np.linspace(.75, 1, 5):                                         # the bare wrist, one pixel wide
        T.dot(x + np.floor(e[0] + (h[0] - e[0]) * t) + (h[0] > e[0]), y + np.floor(e[1] + (h[1] - e[1]) * t), SKIN, 4.4 if far else 5.0)
    u, v = x + np.floor(h[0]), y + np.floor(h[1])
    if up == 'palm':                                                         # a hollow hand for the rain
        cells = ((0, 0), (0, 1), (1, 1), (2, 1), (3, 0))
    elif up:                                                                 # an open hand, its thumb towards him
        cells = ((1, -1), (2, -1), (0, 0), (1, 0), (2, 0), (1, 1))
    else:
        cells = ((0, 0), (1, 0), (0, 1), (1, 1))
    for i, j in cells:
        T.dot(u + i, v + j, SKIN, 4.6 if far else 5.6 if up else 5.4)


def trowel(T, x, y, laid):
    if laid:
        for i, (r, s) in enumerate((('dl_paint_red', 4.4), ('dl_paint_red', 4.4), ('dl_tin', 7.0), ('dl_tin', 7.0), ('dl_tin', 8.0))):
            T.dot(x + i, y, r, s)
    else:
        T.dot(x, y - 1, 'dl_paint_red', 4.6)
        T.dot(x, y + 2, 'dl_tin', 7.0)
        T.dot(x + 1, y + 2, 'dl_tin', 8.0)
        T.dot(x + 1, y + 3, 'dl_tin', 7.0)


def man(T, p, art):
    y = FOOT + DOWN[art]
    name = at_pose(ACT, p)
    body, look, near, far = POSE[name]
    hx, up, s = SHAPE[body]
    T.put((YY == y + 1) & (XX >= HX - 1) & (XX <= HX + 14), 'dl_cloth_teal', 3.4)
    if name not in ('press', 'push'):
        trowel(T, HX + 14, y, True)
    if far:
        limb(T, (s[0] + 1.5, s[1]), far, HX, y, True)
    T.sprite(BODY[body], HX, y, HE)
    T.sprite(HEAD[look], HX + hx, y - up + 1, HE)
    T.sprite(BACKHAT if look == 'up' else HAT, HX + hx - 1, y - up - 6, HE)
    if name in ('press', 'push'):
        trowel(T, HX + np.floor(near[0]), y + np.floor(near[1]), False)
    limb(T, s, near, HX, y, up='palm' if name.startswith('palm') else name.startswith('wave'))


def glad(T, p, art):
    """The first sun on the crown of his hat."""
    hx, up, _ = SHAPE[POSE[at_pose(ACT, p)][0]]
    for i in (3, 4):
        T.dot(HX + hx - 1 + i, FOOT + DOWN[art] - up - 9, 'dl_straw', 9.0)


# ---- the light: the shadow's edge walks over the garden with the ship
def shade(k, foot):
    """0 in the sun, 1 in the ship's shadow, for things that stand on row `foot` (an array): a soft edge three columns wide."""
    b = bow(k)
    slant = .6 * (foot - LAWN).clip(0, None)
    a = ((XX - (b - 9 - slant)) / 4).clip(0, 1)
    c = ((b + LONG - 6 - slant - XX) / 4).clip(0, 1)
    return np.round(np.minimum(a, c) * 3) / 3


DEEP = ((8, 0), (18, 1), (27, 1), (37, 0))          # how much of the sky she has taken away, by frame


def scene(k, art):
    k = k % FRAMES
    d = DOWN[art]
    T = Tones()
    beyond(T, art)
    ship(T, k, art)
    behind = T.step.copy(), T.name.copy()
    garden(T, k, art)
    cottage(T, art)
    foot = np.where(YY > LAWN + d, YY - d, LAWN)
    him = np.zeros((N, N))

    def stand(row, draw, *a):
        """Paint something upright that stands on `row`: the shadow takes it in one piece."""
        was = T.step.copy(), T.name.copy()
        draw(T, *a)
        foot[(T.step != was[0]) | (T.name != was[1])] = row

    stand(47, washing, k, art)
    for x, how in BACK:
        stand(54, plant, how, x, 54 + d)
    stand(FOOT, plant, 'tall', 1, FOOT + d)
    stand(FOOT, small, LEAF[at_pose(DROOP, k)], FOOT + d)
    stand(58, ware, k, art)
    was = T.step.copy(), T.name.copy()
    stand(FOOT, man, beat(k), art)
    him[(T.step != was[0]) | (T.name != was[1])] = 1                        # he is near us, and the garden's light still reaches him
    if 40 <= k < 46:
        glad(T, beat(k), art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    here = (T.step != behind[0]) | (T.name != behind[1])
    t = (np.where(here, shade(k, foot), 0) * (1 - .3 * him))[..., None]
    deep = np.round(np.interp(k, *zip(*DEEP)) * 3) / 3
    cool = np.array([.73, .77, .84]) * (1 - deep * np.array([.18, .16, .12]))
    return im * (1 - t + t * cool)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'passing ship')


if __name__ == '__main__':
    skies = {'forenoon over the garden': [(y, pk.shade('dl_fountainnoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
