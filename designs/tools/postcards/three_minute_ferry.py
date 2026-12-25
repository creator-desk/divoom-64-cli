"""three-minute-ferry: one of the Greece series, for 6 June 2028. A white ferry drops its ramp at a small island harbour and everything goes on and off at once; then the quay is empty, and one suitcase is left standing with a cat on it. For a 64x64 LED panel.

The picture. Early afternoon, a deep blue sky and a deep blue sea. The stern of a big white ferry stands square to a quay of grey stone: a dark open car deck, one row of small windows, one sea-green band, a funnel to the right of the middle and a thin mast to the left. A low dry headland at the right, a white mole with a small plain lantern at the left, an iron bollard. Down the right side of the ramp come a rider on a red scooter, a man with a red rucksack, a parent with a child by the hand, a man with two crates of tomatoes and a woman with a potted plant. Up the left side go a rider on a blue scooter, two men with a mattress between them, and a woman in a yellow dress with a white and brown goat on a pale rope with a blue collar. The suitcase is hers.

The story (48 frames at 200 ms, on a three-frame beat; the ship moves on every frame while she is under way). The loop begins in the thick of it. The woman has run off the ship after her goat, has had one hand on the suitcase, and now needs both for the rope: the goat braces its forelegs, then gives in, and she takes it aboard. The last passenger is still on the edge of the quay when the ramp lifts. The ferry draws away and goes behind the headland, and her wake smooths out. A grey tabby comes in from the left, looks up at the suitcase, jumps on it, turns about and sits, with the tip of its tail moving, while the water is empty.

How the loop closes. A ferry comes round the headland and backs up to the quay; a scooter rolls up to wait for her. The ramp comes down, the cat jumps off and runs, and the woman and the goat are the first ashore, straight to the suitcase. She puts a hand on it, the goat pulls, and it is left standing again.

The face. The light text pair stands on the deep top of the sky. The ship is lower there than in the art version: the hull and one flat deck house, with nothing of it above row 27, so nothing moves beside the clock. The art version has the upper decks, the funnel and the mast, and a sky that grows pale towards the horizon.

Facts, each from a page that was read or from the summary a search gave of it. A naval design listing of an open ferry for short Greek crossings: 66.75 m long, 15.50 m wide, a ramp about 7.5 m long and 8.5 m wide. A sale listing of a ferry of that trade: 77.10 m by 17.00 m, with ramps 7.20 m clear. A native goat of the Sporades, described by a breeders' site: 81 cm at the withers for males and 68 cm for females, both with horns. A project of citizen science on animals: a cat is about 50 cm long without the tail and 30 to 35 cm at the shoulder. A double mattress is 140 by 190 or 200 cm.

Not found in a source of that kind: how long a ferry stays at a small island. The three minutes are the plan's; travel guides say only that the stop is short, some ten to twenty minutes. Nor was a rule found for who walks on which side of the ramp; one guide says that people on foot use the side of it. Down on the right and up on the left is set here.

Sizes. People ten rows for about 1.75 m, or 5.7 px to the metre. The mattress is 10 px of pale cloth, 1.8 m; the goat 9 rows with its horns, half as large again as life; the cat 10 rows sitting and the suitcase 9 by 6, two to three times life, so that they can be seen from across a room.

Where it departs from them. The hull is 42 px wide in the art version, which would be 7.4 m beside these people: the ship is drawn at under half her size, or she would fill the panel to its edges. Her ramp is 28 px at the hinge and 36 on the quay, 5 to 6 m. She arrives and leaves stern on and shrinks by perspective only; a real one turns. Three minutes pass in under ten seconds. She is no particular ship, and the harbour is no particular harbour: no name, no emblem, no flag.

Set here for the series: `STILLS`, nine sizes of the ship for each version, every row of each set by hand, so that the frame round the closed ramp, the strip of windows and the green band hold at every size; three groups of people on beats one frame apart, so that a crowd of twelve changes little of the picture in any one step; `mend`, which gives the few pixels that two moving things share a steady colour, only where something moves and never in what stands still.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'three-minute-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Three Minutes", "category": "creative",
        "description": "A small island harbour, a big white ferry, and about three minutes. The ramp comes down and everything goes on and off at once: scooters, crates of tomatoes, a mattress, and a goat that would rather stay ashore. It takes both hands to get the goat aboard. Then the ramp lifts, the ship is gone, and the quay is quiet again: water, sun, one suitcase, and a cat who has been waiting for just such a seat. "
                       "#greece #ferry #cyclades #cat #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'gr_aegeansky': pk.make_ramp(['#102660', '#1A4A96', '#2E78C6', '#62A8E2', '#A6D4F0', '#E8F6F6']),
    'gr_noonsea': pk.make_ramp(['#081C4C', '#0C3E84', '#1468B4', '#3C9CD0', '#90D0E4', '#F0FCF6']),
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'gr_doorlight': pk.make_ramp(['#1A1820', '#38302E', '#6C5C4C', '#AE9A7C', '#ECDCB4', '#FFFCEA']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_cardinalred': pk.make_ramp(['#3C0818', '#84101E', '#C81E22', '#F04A34', '#FF947A', '#FFE0D0']),
    'gr_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'gr_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'gr_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('gr_limewall', 'gr_aegeansky', 'gr_doorlight',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the ship: nine stills, the size of each drawn by hand. A still is a list of blocks: (first row, columns to the left of her middle, columns to the right of it, a letter for each row).
#      T bright edge, W white, O the row of small windows, G glass in one strip, g and l the shade and the rail of the open deck, B the green band, P the closed ramp between its posts, R a rib across it, D the waterline, S the funnel's grey top, M the mast
HORIZON, QUAY, HINGE = 29, 47, 45
STILLS = {
    'art': [(32, [(29, 21, 21, 'TWOWWBBWPPRPPRPPPD'), (24, 18, 18, 'WglgW'), (18, 15, 14, 'T'), (19, 14, 13, 'lWWWW'), (11, -2, 10, 'SSSWWWW'), (9, 9, -8, 'M' * 9)]),
            (32, [(29, 20, 20, 'TWGWWBBWPPRPPRPPD'), (24, 16, 16, 'WglgW'), (20, 13, 12, 'TWWW'), (14, -2, 9, 'SSWWWW'), (12, 8, -7, 'M' * 8)]),
            (32, [(29, 18, 18, 'TWGWBBWPPPRPPRPD'), (24, 15, 15, 'WglgW'), (20, 12, 11, 'TWWW'), (14, -2, 8, 'SSWWWW'), (12, 8, -7, 'M' * 8)]),
            (32, [(29, 17, 17, 'TWGWBWPPPPRPPD'), (25, 14, 14, 'WWGW'), (21, 11, 10, 'TWWW'), (16, -2, 7, 'SSWWW'), (14, 7, -6, 'M' * 7)]),
            (32, [(29, 15, 15, 'TWGWBWPPPPRPD'), (25, 13, 13, 'WWGW'), (22, 10, 9, 'TWW'), (17, -2, 6, 'SSWWW'), (15, 6, -5, 'M' * 7)]),
            (33, [(29, 13, 13, 'TWGBWPPPRPD'), (26, 11, 11, 'WGW'), (23, 9, 8, 'TWW'), (19, -1, 5, 'SWWW'), (18, 5, -4, 'M' * 5)]),
            (35, [(29, 10, 10, 'TWGBWPPPD'), (26, 9, 9, 'WGW'), (24, 7, 6, 'TW'), (21, 0, 3, 'SWW')]),
            (39, [(29, 7, 7, 'TGBWPD'), (27, 6, 6, 'WW'), (25, 5, 4, 'TW'), (23, -1, 3, 'SW')]),
            (45, [(29, 4, 4, 'TGBD'), (27, 3, 3, 'WW'), (25, 0, 2, 'SW')])],
    'face': [(32, [(33, 20, 20, 'TOBWPPRPPRPPPD'), (30, 17, 16, 'T'), (31, 16, 15, 'gW'), (28, -3, 10, 'SW')]),
             (32, [(33, 19, 19, 'TGBWPPRPPRPPD'), (30, 16, 15, 'TGW'), (28, -3, 9, 'SW')]),
             (32, [(32, 18, 18, 'TGBWPPPRPPRPD'), (30, 14, 13, 'TG'), (28, -3, 8, 'SW')]),
             (32, [(32, 17, 17, 'TGBWPPPRPPD'), (30, 13, 12, 'TG'), (28, -3, 7, 'SW')]),
             (32, [(32, 15, 15, 'TGBWPPPRPD'), (30, 12, 11, 'TG'), (28, -3, 6, 'SW')]),
             (33, [(31, 13, 13, 'TGBWPPRPD'), (30, 10, 10, 'T'), (28, -2, 5, 'SW')]),
             (35, [(31, 10, 10, 'TGBWPPD'), (30, 8, 7, 'T'), (29, -1, 3, 'S')]),
             (39, [(31, 7, 7, 'GBPD'), (30, 5, 5, 'T'), (29, 0, 2, 'S')]),
             (45, [(31, 4, 4, 'GD'), (30, 3, 3, 'T')])]}
#      frame of the story: the still, None when she is behind the headland; and how far the ramp is down (0 shut, 4 on the quay)
SHIP = {0: 0, 27: 1, 28: 2, 29: 3, 30: 4, 31: 5, 33: 6, 34: 7, 35: 8, 36: None, 38: 8, 39: 7, 40: 6, 41: 5, 43: 4, 44: 3, 45: 2, 46: 1, 47: 0}
RAMP = {0: 1, 1: 2, 2: 3, 3: 4, 23: 3, 24: 2, 25: 1, 26: 0, 47: 0}
ROWS = {'T': ('gr_limewall', 8.6), 'W': ('gr_limewall', 6.6), 'B': ('gr_cloth_teal', 5.4), 'D': ('gr_noonsea', 2.3), 'S': ('gr_steel', 4.0), 'M': ('gr_steel', 5.3),
        'O': ('gr_limewall', 1.4), 'G': ('gr_limewall', 2.6), 'g': ('gr_limewall', 3.0), 'l': ('gr_limewall', 5.4), 'P': ('gr_limewall', 4.0), 'R': ('gr_limewall', 3.7)}


def ship(T, k, art):
    """Her stern, square to us, as one of the stills; at the quay with the car deck open behind the ramp."""
    n = at_pose(SHIP, k)
    if n is None:
        return
    cx, blocks = STILLS['art' if art else 'face'][n]
    for y0, left, right, rows in blocks:
        x0, x1 = cx - left, cx + right - 1
        wide = x1 - x0 + 1
        side = max(1, wide // 11) if wide > 3 else 0
        MOVES[box(x0, y0, x1, y0 + len(rows) - 1)] = n > 0
        for y, c in enumerate(rows, y0):
            on = box(x0 + (c == 'D'), y, x1 - (c == 'D'), y)
            if c in 'TBDSM':
                T.put(on, *((ROWS[c][0], 3.2) if c == 'D' and n > 6 else ROWS[c]))
                continue
            T.put(on, 'gr_limewall', np.where(XX > x1 - side, 4.8, 6.6))
            edge = {'P': round(wide / 6), 'R': round(wide / 6), 'O': 4, 'G': wide > 8 and max(1, (wide - 1) // 17), 'g': 2, 'l': 2}.get(c)
            if edge is not None:
                T.put(box(x0 + edge, y, x1 - edge, y) & ((c != 'O') | ((XX - x0) % 3 > 0)), *ROWS[c])
    down = at_pose(RAMP, k)
    if down:
        T.put(box(18, 36, 45, 44), 'gr_doorlight', np.where(YY > 43, 2.0, 1.0))
        if down < 4:
            ramp(T, down)


def ramp(T, down):
    """The ramp hangs from its hinge at the sill; two chains hold its corners."""
    end = {1: 39, 2: 43, 3: 47, 4: 52}[down]
    y0, y1 = min(HINGE, end), max(HINGE, end)
    t = np.clip((YY - HINGE) / (end - HINGE), 0, 1)
    wide = 14 + (4 if down > 2 else 0) * t
    on = (np.abs(XX + .5 - 32) < wide) & (YY >= y0) & (YY <= y1)
    T.put(on, 'gr_steel', np.where(YY % 2 == 0, 4.4, 4.0) + .6 * (down < 3))
    if down < 2:
        T.put(on, 'gr_limewall', 4.0)
    T.put(on & (YY == end), 'gr_steel', 7.6 if down == 3 else 5.8)
    for side in (-1, 1) if down > 2 else ():
        a, b = (32 + side * 13.5, 36.5), (32 + side * 17.5, end + .5)
        T.put(seg(a, b, .5), 'gr_steel', 6.0)


def seg(a, b, r):
    """The pixels within r of the line from a to b (points in columns and rows, a pixel's middle at .5)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy) <= r


# ---- the harbour
def land(T, front):
    """A low dry headland at the right, where the ships come round."""
    top = np.interp(XX, (43, 47, 52, 57, 63), (31, 28, 26.4, 25.6, 26.4))
    on = (YY >= np.round(top)) & (XX >= 44) & (YY <= 31)
    T.put(on, 'gr_dryearth', np.where(YY < np.round(top) + 1, 4.6, 3.4))
    T.put(on & (YY == 31), 'gr_dryearth', 2.0)


def sea(T, k, art):
    T.put(YY < HORIZON, 'gr_aegeansky', whole(np.interp(YY, (0, 12, 25, 31), (0, .3, 1.0, 2.0)), 4))
    if art:
        T.put(YY < HORIZON, 'gr_aegeansky', whole(np.interp(YY, (0, 10, 20, 28), (1.2, 3.0, 5.0, 6.0)), 4))
    T.put(YY >= HORIZON, 'gr_noonsea', whole(np.interp(YY, (29, 33, 46), (4.4, 3.4, 2.4)), 2))
    a = _hash(np.floor((XX + 7 * _hash(YY, 1, 2)) / 5), YY, 11)
    wave = np.sin(2 * np.pi * (k / FRAMES + _hash(np.floor((XX + 7 * _hash(YY, 1, 2)) / 5), YY, 5)))
    T.lift((YY > HORIZON + 1) & (YY < QUAY) & (a > .62), whole(.7 + .5 * wave, 2))


def wake(T, k, art):
    """What she leaves on the water: a pale lane from the quay to her stern, which smooths out behind her."""
    if not 27 <= k < 43:
        return
    cx, ((y0, half, _, rows), *_) = STILLS['art' if art else 'face'][at_pose(SHIP, k) if k < 36 else 8]
    foot = y0 + len(rows)
    was = STILLS['art' if art else 'face'][at_pose(SHIP, max(27, k - 3)) if k < 39 else 8][1][0]             # the water she has just left stays dark for a moment
    t = np.clip((YY + .5 - foot) / max(1, QUAY - foot), 0, 1)
    mid, wide = cx + (32 - cx) * t ** .7, half - 2 + (17 - half) * t
    on = (YY > max(foot, was[0] + len(was[3]))) & (YY < QUAY) & (np.abs(XX + .5 - mid) < wide * (.8 + .4 * _hash(YY, 3, 8)))
    T.lift(on, whole((1.4 - .5 * t) * np.clip((43 - k) / 9, 0, 1) - .5 * (_hash(np.floor(XX / 3), YY, 4) > .6), 2).clip(0))


def quay(T):
    on = YY >= QUAY
    T.put(on, STONE, 4.4)
    row = np.digitize(YY, (51, 55, 60))
    away = np.floor(32 + (XX + .5 - 32) / (1 + .035 * (YY - QUAY)))                          # the joints run together with distance
    seam = sum((row == r) & np.isin(away, c) for r, c in enumerate(((4, 23, 40, 57), (13, 33, 50), (6, 26, 44), (17, 37, 53)))) > 0
    T.put(on & (np.isin(YY, (51, 55, 60)) | seam), STONE, 4.1)
    T.put(YY == QUAY, STONE, 7.0)
    T.put(YY == QUAY + 1, STONE, 5.4)
    T.sprite(['kKKk', '.kk.', '.kk.', 'kkkk'], 1, QUAY + 2, {'k': ('gr_steel', 2.6), 'K': ('gr_steel', 4)})          # an iron bollard


STONE = 'gr_greystone'


def mole(T):
    T.put(box(0, 35, 8, 37), 'gr_limewall', 5.6)
    T.put(box(0, 35, 8, 35), 'gr_limewall', 8.0)
    T.put(box(0, 38, 8, 38), 'gr_noonsea', 1.2)
    T.put(box(6, 31, 7, 34), 'gr_limewall', 7.4)
    T.put(box(6, 30, 7, 30), 'gr_tangerine', 4.4)


# ---- people, ten rows high, drawn facing right. h hair, s skin, b shirt, a the near sleeve, S the hand, l near leg, L far leg, k shoes, R what is on the back
STEP = {0: ['..lll.', '.LL.l.', '.k..k.'], 1: ['..lll.', '..Ll..', '..kk..']}
BACK = ['..hhh.', '..hss.', '..hss.', '...s..', 'RRbab.', 'RRbaS.', '.Rbab.']
CRATE = ['..hhh.......', '..hss.tTutTu', '..hss.wwwwww', '...s..wvvvvw', '..bab.wwwwww', '..babbzzzzzz', '..bbaSzzzzzz']
PAIR = ['..hhh......', '..hes......', '..hss......', '...s...jjj.', '..bab..jqq.', '..bbab.jqq.', '..bbbaSccc.']
PLANT = ['..hhh..g.g', '..hss.gG.g', '..hss..gGg', '...s..ggG.', '..bab..gG.', '..babb.pp.', '..bbaSpppp']
MOTO = ['...ooo.....', '...oooo....', '...oovv....', '....ss.....', '...bbb..H..', '...bbaaSH..', '...bbb..m..', '..mmlll.mm.', '.mmmmLlmmm.', '.WcWm.k.WcW', '.WWW....WWW']


def tones(**k):
    return dict(k)


def person(skin, hair, shirt, legs, **more):
    (bn, bs), (ln, ls) = shirt, legs
    return tones(h=hair, s=skin, S=skin, b=shirt, a=(bn, bs - 1.2), l=legs, L=(ln, ls - .8), k=('gr_dog', 3.2), **more)


FOLK = {'rucksack': (BACK, person(('gr_skincoffee', 4.8), ('gr_hair', .8), ('gr_mustard', 5.2), ('gr_denim', 3.4), R=('gr_cardinalred', 4.2))),
        'crates': (CRATE, person(('gr_skinolive', 4.6), ('gr_hair', 8.4), ('gr_shirtblue', 4.4), ('gr_dryearth', 2.6), t=('gr_cardinalred', 4.4), T=('gr_cardinalred', 6.4), u=('gr_youngleaf', 3), w=('gr_dryearth', 5.4), v=('gr_dryearth', 1.0), z=('gr_dryearth', 3.4))),
        'two': (PAIR, person(('gr_skinlight', 5), ('gr_ginger', 3.4), ('gr_violetshade', 6.4), ('gr_denim', 4.4), e=('gr_dog', 1.4), j=('gr_ginger', 4.0), q=('gr_skinlight', 5), c=('gr_cloth_teal', 4.4))),
        'plant': (PLANT, person(('gr_skinumber', 5.2), ('gr_hair', 1.0), ('gr_peony', 4.0), ('gr_denim', 3.6), g=('gr_youngleaf', 4.4), G=('gr_youngleaf', 2.6), p=('gr_clay', 4.6))),
        'red scooter': (MOTO, person(('gr_skinwheat', 5), ('gr_hair', 2), ('gr_paint_green', 6.4), ('gr_denim', 3.8), o=('gr_coral', 5.4), v=('gr_steel', 2.6), c=('gr_steel', 6), m=('gr_coral', 4.4), H=('gr_steel', 2.6), W=('gr_steel', 2.6))),
        'blue scooter': (MOTO, person(('gr_skinchestnut', 5), ('gr_hair', 1), ('gr_tangerine', 5.0), ('gr_denim', 3.8), o=('gr_limewall', 5.6), v=('gr_steel', 2.6), c=('gr_steel', 6), m=('gr_shirtblue', 3.6), H=('gr_steel', 2.6), W=('gr_steel', 2.6)))}


def figure(T, who, x, foot, p, flip=False, dim=1.0):
    rows, legend = FOLK[who]
    if len(rows) == 7:
        n = len(rows[0])
        legs = [r.ljust(n, '.') for r in STEP[p % 2]]
        if who == 'two':
            legs = [a[:6] + b for a, b in zip(legs, (['.ccc.', '.J.J.', '.k.k.'] if p % 2 else ['.ccc.', '..JJ.', '..kk.']))]
            legend = {**legend, 'J': ('gr_skinlight', 4.6)}
        rows = rows + legs
    lay(T, rows, x, foot, legend, flip, dim)


def lay(T, rows, x, foot, legend, flip=False, dim=1.0):
    """A sprite with a soft shadow under what stands; dim: how far it has come out of the dark deck."""
    on = T.sprite(rows, x, foot, legend, flip)
    DIM[on] = dim
    MOVES[on] = True
    return on


DIM = np.ones((N, N))
MOVES = np.zeros((N, N), bool)          # where something that moves is drawn in this frame
#      off the ship, down the right side of the ramp and away to the right: first pose in full light, first column, columns a pose
OFF = {'red scooter': (3, 36, 5), 'rucksack': (5, 40, 5), 'two': (8, 39, 5), 'crates': (11, 39, 5), 'plant': (13, 39, 5)}
#      on to the ship: pose: (column, row, light)
RIDE = {28: (59, 61, 1), 29: (55, 61, 1), 30: (52, 61, 1), 31: (51, 61, 1), 0: (51, 61, 1), 1: (50, 61, 1), 2: (44, 61, 1), 3: (38, 60, 1), 4: (31, 57, 1), 5: (26, 53, 1), 6: (23, 49, 1), 7: (22, 46, .6), 8: (22, 45, .25)}
BEDS = {1: (62, 61, 1), 2: (57, 61, 1), 3: (52, 61, 1), 4: (47, 61, 1), 5: (42, 61, 1), 6: (38, 61, 1), 7: (33, 61, 1), 8: (27, 58, 1), 9: (22, 54, 1), 10: (20, 50, 1), 11: (18, 46, .45)}


def leave(T, p):
    """The stream off the ship; whoever is farther down stands in front."""
    jobs = []
    for who, (start, x0, pace) in OFF.items():
        n = (p - start + 1) % 32
        x = x0 + pace * (n - 1)
        if n < 13 and x < N:
            jobs.append((min(52, 45 + (0, 1, 3, 5, 7)[min(n, 4)]), who, x, .45 if n == 0 else 1))
    for foot, who, x, dim in sorted(jobs):
        figure(T, who, x, foot, p, dim=dim)


def board(T, p):
    if p in RIDE:
        x, foot, dim = RIDE[p]
        figure(T, 'blue scooter', x, foot, p, True, dim)
    if p in BEDS:
        mattress(T, *BEDS[p], p)


BED = ['.hhh..........iii', '.hes..........tei', '.hssmmmmmmmmmmtti', '..s.mmmMmmmmmm.t.', '.babmmmmmmMmmmcCc', '.baSmmMmmmmmMmSCc', '.bbbMMMMMMMMMMccc']
BEDLEGS = {0: ['.lll..........ddd', '.L.l..........d.D', '.k.k..........k.k'], 1: ['.lll..........ddd', '..Ll..........dD.', '..kk..........kk.']}


def mattress(T, x, foot, dim, p):
    legend = {**person(('gr_skinolive', 5), ('gr_hair', 4.4), ('gr_coral', 5.2), ('gr_denim', 3.8)), **tones(e=('gr_dog', 1.4), i=('gr_hair', 1), t=('gr_skinchestnut', 5), c=('gr_cloth_green', 5.4), C=('gr_cloth_green', 4), d=('gr_dryearth', 2), D=('gr_dryearth', 1.4), m=('gr_cloth_white', 4.8), M=('gr_cloth_white', 3.6))}
    lay(T, BED + BEDLEGS[p % 2], x, foot, legend, False, dim)


# ---- the woman with the goat, the suitcase, the cat
DRESS = ['.hhhh', 'hhses', 'hhsss', 'hhs..', '.yyy.', '.yyy.', 'yyyyy']
WALKS = {0: ['..ss.', '.S..s', '.k..k'], 1: ['..ss.', '..Ss.', '..kk.']}
HER = dict(e=('gr_dog', 1.2), h=('gr_hair', .8), s=('gr_skinchestnut', 5), S=('gr_skinchestnut', 4.2), y=('gr_cloth_yellow', 5), k=('gr_coral', 3.4))
#      her arms: the pixels from the shoulder to the hand, in columns ahead of her and rows down
SHOULDER = (2, 4)
ARMS = {'lead': [(3, 5), (4, 5), (5, 4)], 'tug near': [(3, 5), (4, 5), (5, 4)], 'tug far': [(3, 5), (4, 4), (5, 4)], 'handle': [(3, 5), (4, 6), (5, 7)], 'lift': [(3, 5), (4, 6), (5, 6)], 'back': [(1, 5), (0, 5), (-1, 4)]}
#      pose: (column, row of her feet, light, faces right, arms, the goat: column, row, how, faces right)
PAIRS = {1: (31, 45, .45, False, ['lead'], (20, 45, 'trot', False)), 2: (25, 50, 1, False, ['lead'], (13, 51, 'trot', False)), 3: (21, 54, 1, False, ['lead'], (8, 55, 'trot', False)),
         4: (17, 58, 1, False, ['lead'], (4, 59, 'trot', False)), 5: (15, 59, 1, True, ['handle', 'back'], (0, 60, 'stand', False)), 6: (15, 59, 1, True, ['lift', 'back'], (0, 60, 'stand', False)),
         7: (13, 60, 1, False, ['lead'], (0, 60, 'brace', True)), 8: (14, 60, 1, False, ['tug near', 'tug far'], (0, 60, 'brace', True)), 9: (15, 60, 1, False, ['tug near', 'tug far'], (1, 60, 'brace', True)),
         10: (15, 59, 1, True, ['back'], (2, 60, 'trot', True)), 11: (16, 57, 1, True, ['back'], (3, 59, 'trot', True)), 12: (18, 55, 1, True, ['back'], (5, 57, 'trot', True)), 13: (22, 50, 1, True, ['back'], (9, 53, 'trot', True)),
         14: (28, 46, .8, True, ['back'], (16, 47, 'trot', True)), 15: (32, 45, .35, True, ['back'], (20, 45, 'trot', True))}
PAIRS[16] = PAIRS[15]
GOAT = {'trot': ['....cc....', '.....ccc..', 't.....bww.', '.t...wwewn', '.bbwwww.v.', '.bbbwww...', '.bbbbww...', '.l.m.m.l..', '.k.k.k.k..'],
        'stand': ['....cc....', '.....ccc..', 't.....bww.', '.t...wwewn', '.bbwwww.v.', '.bbbwww...', '.bbbbww...', '.ll...ll..', '.kk...kk..'],
        'brace': ['....cc....', '.....ccc..', 't.....bww.', '.t...wwewn', '..bwwww.v.', '.bbbwww...', '.bbbb.ll..', '.ll....ll.', '..kk....kk']}
GOAT['trot together'] = GOAT['trot'][:-2] + ['..lm.ml...', '..kk.kk...']                   # the other step: its feet in two pairs under it
HIDE = dict(n=('gr_dog', 5), c=('gr_hair', 2.6), w=('gr_cloth_white', 5), b=('gr_dog', 4), B=('gr_dog', 4), e=('gr_hair', .4), v=('gr_cloth_white', 5), t=('gr_dog', 4), l=('gr_cloth_white', 4.4), m=('gr_cloth_white', 3.4), k=('gr_hair', 4.4))


def her(T, p, down):
    if p not in PAIRS or down < 2:
        suitcase(T)
        return
    x, foot, dim, right, arms, (gx, gfoot, how, gright) = PAIRS[p]
    at = lambda i, j: (x + (i if right else 4 - i), foot - 10 + j)
    lay_her = lambda: lay(T, DRESS + WALKS[p % 2 if how == 'trot' else 1], x, foot, HER, not right, dim)
    hands = {a: at(*ARMS[a][-1]) for a in arms}
    x1, y1 = hands.get('back') or hands.get('tug near') or hands['lead']
    x0, y0, way = gx + (5 if gright else 4), gfoot - 6, 1 if gright else -1
    taut = how != 'trot'
    n = max(1, abs(x1 - x0))
    for i in range(n):                                                                       # the rope, one pixel thick, from the nape to her hand; it sags unless one of them pulls
        t = i / n
        c, r = x0 + i * (1 if x1 > x0 else -1), int(np.floor(y0 + (y1 - y0) * t + (0 if taut else 1.2 * np.sin(np.pi * t)) + .5))
        T.dot(c, r, 'gr_wool', 7.0)
        if 0 <= c < N:
            DIM[r, c] = dim
            MOVES[r, c] = True
    lay(T, GOAT['trot together' if how == 'trot' and min(p, 15) % 2 else how], gx, gfoot, HIDE if dim == 1 else HIDE | {'m': HIDE['l']}, not gright, dim)
    for c, r in ((x0, gfoot - 5), (x0 + way, gfoot - 4)):
        T.dot(c, r, 'gr_denim', 4.8)
    lay_her()
    suitcase(T, p == 6)
    for a in arms[::-1]:
        for n, (i, j) in enumerate(ARMS[a]):
            c, r = at(i, j)
            T.dot(c, r, 'gr_skinchestnut', 4.0 if a in ('back', 'tug far') else 5.0)
            if 0 <= c < N and 0 <= r < N:
                DIM[r, c] = dim
                MOVES[r, c] = True


def suitcase(T, up=0):
    lay(T, ['...rrr...', 'BbbbbbbbB', 'BbbbbbbbB', 'BbbbbbbbB', 'BbbbbbbbB', 'BddddddddB'[:8] + 'B'], 17, 61 - up, dict(r=('gr_hair', 2.6), B=('gr_mustard', 3.4), b=('gr_mustard', 5.2), d=('gr_mustard', 4.2)))


#      the cat, grey tabby: G the dark stripes, w white, e eyes, p nose, f the far legs of the leap up and of the leap down
CAT = {'walk a': ['t......G..G.', 't......gGgg.', 't......gegg.', '.tgGgGgggggp', '..gGgGggww..', '..ggggggg...', '..g.g..g.g..', '.g...g.g..g.'], 'walk b': ['.t.....G..G.', '.t.....gGgg.', '.t.....gegg.', '.tgGgGgggggp', '..gGgGggww..', '..ggggggg...', '...gg..gg...', '...gg..gg...'],
       'look': ['.......G..G.', 't......gegGp', 't......gggg.', 't.....gggw..', '.tgGgGggw...', '..gGgGggw...', '..gggg.gg...', '..gg...gg...'],
       'leap': ['.........G..G.', '.........gGgg.', '.........gegg.', 't......gGggggp', '.t...gGgGgww..', '..tgGgGgggg...', '..ggGgg.ffggg.', '.gg..ff...ff..', 'gg..ff........'],
       'drop': ['..t............', '..t............', '..tgg....G..G..', '..ggGgG..gGgg..', '.gggGgGgGgegg..', 'gg.ffgGgGgggggp', '..ff..ggggww...', '.........ff.gg.', '..........ff.gg', '...........f..g'],
       'stand': ['t......G..G.', 't......gGgg.', 't......gegg.', '.tgGgGgggggp', '..gGgGggww..', '..ggggggg...', '..gg...gg...', '..gg...gg...'],
       'sit': ['G.....G..', 'gG...Gg..', 'ggGgGgg..', 'gegggeg..', 'ggwpwgg..', '.gwwwg...', '.ggwgg...', '.gGwgGg..', '.ggwgggG.', '.wwgwwtt.']}
CAT['flick'] = CAT['sit'][:-2] + ['.ggwgggGt', '.wwgwwttt']
FUR = dict(g=('gr_steel', 7.2), G=('gr_steel', 3.8), t=('gr_steel', 4.6), w=('gr_cloth_white', 8.4), e=('gr_youngleaf', 1.0), p=('gr_steel', 2.6), f=('gr_steel', 5.6))
CATS = {17: (-9, 61, 'walk a', 1), 18: (-5, 61, 'walk b', 1), 19: (-1, 61, 'walk a', 1), 20: (3, 61, 'walk b', 1), 21: (5, 61, 'stand', 1), 22: (5, 61, 'look', 1), 23: (6, 58, 'leap', 1), 24: (15, 55, 'stand', 1), 25: (16, 55, 'stand', 0), 26: (18, 55, 'sit', 1), 28: (18, 55, 'flick', 1), 29: (18, 55, 'sit', 1), 31: (5, 60, 'drop', 0), 0: (-3, 61, 'walk a', 0), 1: None}


def cat(T, p):
    at = at_pose(CATS, p)
    if at and not 1 <= p < 17:
        x, foot, how, right = at
        lay(T, CAT[how], x, foot, FUR, not right)


START = 12          # the loop begins in the thick of it


def scene(k, art):
    k = (k + START) % FRAMES
    p = beat(k)
    T = Tones()
    DIM[:] = 1
    MOVES[:] = False
    sea(T, k, art)
    wake(T, k, art)
    small = at_pose(SHIP, k) in (None, 8)
    if small:
        ship(T, k, art)
    land(T, True)
    mole(T)
    if not small:
        ship(T, k, art)
    quay(T)
    if at_pose(RAMP, k) > 2:
        ramp(T, at_pose(RAMP, k))
    leave(T, beat((k - 2) % FRAMES))
    board(T, beat((k - 1) % FRAMES))
    her(T, p, at_pose(RAMP, k))
    if at_pose(RAMP, k) == 2:                                                                 # the ramp stands in front of whoever waits behind it
        behind = box(0, 43, 63, 47) & MOVES & (YY < 47)
        ramp(T, 2)
        DIM[behind] = 1
    beam = MOVES & (DIM < 1) & (YY == 35)                                                    # whoever is still inside passes under the green band
    T.put(beam, *ROWS['B'])
    DIM[beam] = 1
    cat(T, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    dark = colours('gr_doorlight', np.full((N, N), 1.6))
    return im * DIM[..., None] + dark * (1 - DIM[..., None])


def uneasy(line):
    """True when a pixel's colours over the loop go up, down and up again too fast for the panel; a little stricter than the kit's own two rules."""
    y = line @ np.array([.299, .587, .114])
    if pk._flickers(y[:, None, None], SPEED / 1000, pk.FLICKER_DELTA - 2, pk.FLICKER_SECONDS):
        return True
    p = pk._peaks(pk.lightness(line[:, None])[:, 0], 7.0)
    return len(p) > 1 and min(np.diff(p + [p[0] + FRAMES])) < 3


def mend(im, moves):
    """Calm those pixels: in one frame, or two, and only where a moving thing is drawn, give the pixel a colour it has a frame earlier or later, or its neighbour's; of those that calm it, the one that shows least. What stands still is never touched. Returns how many are left."""
    old, left = im.copy(), 0
    for y, x in np.argwhere([[uneasy(old[:, y, x]) for x in range(N)] for y in range(N)]):
        ways = {}
        for k in np.flatnonzero(moves[:, y, x]):
            side = [old[k, v, u] for v, u in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)) if 0 <= v < N and 0 <= u < N]
            for c in [old[k - 1, y, x], old[(k + 1) % FRAMES, y, x]] + side:
                if (c != old[k, y, x]).any():
                    ways[k, tuple(c)] = sum(sorted(np.abs(c - s).sum() for s in side)[:2]) + .2 * np.abs(c - old[k, y, x]).sum() + 40
        one = sorted((cost, [way]) for way, cost in ways.items())
        two = [(a + b, v + w) for i, (a, v) in enumerate(one) for b, w in one[:i] if v[0][0] != w[0][0]]
        for _, way in sorted(one + two, key=lambda t: t[0])[:6000]:
            line = old[:, y, x].copy()
            for k, c in way:
                line[k] = c
            if not uneasy(line):
                im[:, y, x] = line
                break
        else:
            left += 1
    return left


_CACHE = {}


def film(art, raw=False):
    if (art, raw) not in _CACHE:
        pairs = [(np.clip(scene(k, art), 0, 255).round(), MOVES.copy()) for k in range(FRAMES)]
        im = np.stack([a for a, _ in pairs])
        if not raw and mend(im, np.stack([m for _, m in pairs])):
            print('some pixels are left to settle')
        _CACHE[art, raw] = im
    return _CACHE[art, raw]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ferry')


if __name__ == '__main__':
    skies = {'the deep sky': [(y, pk.shade('gr_aegeansky', s)) for y, s in ((0, 0), (24, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
