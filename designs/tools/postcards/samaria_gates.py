"""samaria-gates: one of the Greece series, for 9 June 2028. At the narrow gates of the Samaria gorge on Crete a line of walkers goes through along the stream, looking up, and a young wild goat waits for a gap in the hats and hops across above them. For a 64x64 LED panel.

The picture. Two walls of rock in slanting beds, blue grey and rust, lean in and go up out of the frame; between them stands a crooked wedge of sky, wide and deep blue at the top, paler and milkier in flat steps on its way down, closed by the next bend of the gorge: the same beds in a haze of grey rose. High up on the right the sun reaches the rock. Low down two ledges jut out towards each other and leave eight columns of air. Under them six walkers go along a gravel path and a run of boards beside a shallow stream and out of sight behind the right wall: a tall man, dark brown, in orange; a fair woman in blue under a sun hat; a child in green with a pink cap; a small one in yellow; and an older pair, he in cream with a straw hat and a stick, she in plum with white hair. Every head is tilted back, though the child in green and the woman in plum watch their feet until they come near the gates.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses counted from the middle of the first leap). The goat stands on the left ledge, the one place nobody looks at, with its head down over the edge: a hat, a cap, a small brown head. It draws a hoof back, crouches, and in the gap behind the family it leaps. A pebble goes over the edge and falls into the stream, well clear of everybody. The smallest walker stops, turns round to the ring in the water, then looks up at the ledge it must have come from: empty. The goat is on the other one, right overhead. The child runs after the others.

How the loop closes. The older pair pass under the goat, the next gap comes, and it leaps back to where it was. The line is a frieze 80 columns long with two gaps in it; it moves on by exactly 80 columns in a loop, so that whoever went out behind the wall comes in again at the left in the right place. The child makes up its lost steps out of sight.

The face. The light text pair stands on the shaded left wall, whose beds are kept within a third of a step of each other above row 26. The wedge of sky, the gap and ledges stand to the right of the clock. Here the wedge is steep, and a long pale foot made it a waterfall; so the far wall stands higher, its sunlit crest closes the sky above the ledges, the sky keeps to its two upper blues, and a flat cloud lies in the wide part, cut off by the right wall. The goat leaps in front of the far rock with its head against the last of the sky, and everything that moves keeps to row 28 and below. In the art version the lower scene stands seven columns further left, the beds have their full rust and the sun its full height.

Facts, from pages that were read. An encyclopedia on the gorge: at the Gates the sides close in to four metres and rise to almost 300 m; the walk in the park is 13 km; it may be visited from 1 May to 31 October; the park was made in 1962, partly as a refuge for the wild goat. A regional guide to Crete: the passage is 3.5 m wide, the path crosses the river several times on large stones, and young goats are often seen near the old village; it gives 15 October as the usual end of the season. Other guides say 3 m, and give the walls anything from 100 to 600 m. A goat breeders' journal on the Cretan goat: 85 cm at the withers on average, pale chestnut in summer, a black line along the spine, a white belly, in males a dark line over the shoulders; an encyclopedia: two horns that sweep back.

Not found in a source: the boards along the stream at this very place, how large a kid's horns are, and that goats jump across at the Gates; two ledges that near each other are invented.

Sizes. 6.2 px to the metre for the walkers: 11 rows for 1.75 m, the tall man 12, the children 10 and 9. The opening is 18 columns at the ground, 2.9 m. At this scale the walls would be 1,860 rows high; 58 are seen.

Where it departs from them. The goat is six rows high at the back, a metre on the scale of the walkers, where a grown one has 85 cm and a young one, at a guess of 60 cm, would have four rows: about one and a half times life size, or nobody would find it. The gap it leaps is eight columns, about 1.3 m on the same scale.

Set here: `AT`, `PACE` and `ROUND` (the frieze), `SMALLEST` (what the child does), `LEAPS` (what the goat does and where it stands), `beds` (the rock's layers), `EDGE_L`, `EDGE_R`, `SKY`, `VEE`, `RIM` and `CLOUD` (the sky and where it ends), `LEVEL` (who looks ahead, and where), and `check_story`, which stops the build when somebody is under the goat in mid-air, when the pebble comes near a walker, or when an arm changes its length.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'samaria-gates'
FRAMES, SPEED = 48, 200
META = {"title": "The Narrowest Place", "category": "nature",
        "description": "At the Gates of the Samaria gorge on Crete the walls stand a few steps apart and go up out of sight. Six walkers go through along the stream, looking up as they go. Just above their hats a young wild goat looks down, waits for a gap in the line, and hops across. One pebble falls. By the time the smallest walker has looked up, there is only an empty ledge. "
                       "#greece #crete #samaria #gorge #wildgoat #hiking #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'gr_gorgewall': pk.make_ramp(['#182032', '#34465C', '#5C7082', '#8E7E7C', '#C07E54', '#F4CC96']),
    'gr_canalwater': pk.make_ramp(['#06343E', '#0C5E68', '#1C8C90', '#58B8B0', '#A6DCD0', '#EEFCF4']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_gorgesky': pk.make_ramp(['#12306E', '#2458A4', '#4A88C8', '#86AAD0', '#B4C2D4', '#DCDEE2']),
    'gr_hazerose': pk.make_ramp(['#4A4C60', '#706C7C', '#94868E', '#B4A29E', '#D2C2B6', '#F2E8DC']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'gr_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'gr_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'gr_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('gr_gorgewall',)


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


# ---- the plan, in the columns of the face; in the art version everything stands SHIFT columns further left and the text's calm wall is gone
SHIFT = {True: 7, False: 0}
FAR = 'gr_hazerose'
LEDGE = 39                                                                    # the row of both ledges' tops
TIP_L, TIP_R = 42, 51                                                         # last column of the left ledge, first of the right one
#      row: column of the wall's edge
EDGE_L = {False: ((0, 41), (2, 43), (4, 46.4), (8, 47.4), (13, 46.8), (18, 48), (23, 47), (28, 46.6), (34, 44.4), (39, 43), (41, 41.5), (44, 39), (47, 40), (50, 38), (53, 39), (64, 37)),
          True: ((0, 27), (5, 31), (9, 32), (14, 36), (19, 37.5), (24, 40.5), (29, 41.5), (34, 43.4), (39, 43), (41, 41.5), (44, 39), (47, 40), (50, 38), (53, 39), (64, 37))}
EDGE_R = {False: ((0, 62.6), (5, 61.4), (9, 60.4), (14, 58.6), (19, 57.6), (24, 55), (29, 54.4), (34, 52), (39, 51), (41, 53), (44, 56), (47, 55), (50, 57), (64, 58)),
          True: ((0, 55), (5, 55.5), (9, 54.5), (13, 57), (18, 56), (23, 56.5), (28, 54.5), (34, 53), (39, 51), (41, 53), (44, 56), (47, 55), (50, 57), (64, 58))}
#      the sky in flat steps, paler and milkier towards the ground: (first row, step); and the V in which it ends: (column, row)
SKYRAMP = 'gr_gorgesky'
SKY = {True: ((0, 2), (12, 3.6), (24, 5.2), (35, 7)), False: ((0, 2), (12, 3.6))}
FARTONE, FARBED, FACET = 3.6, 1.5, -.5
VEE = {True: ((42, 39), (44, 41), (45, 42), (46, 43.4), (47.5, 41.6), (49, 41), (51, 39)),
       False: ((45, 29.5), (46, 30.5), (48, 30.5), (49, 31.5), (50, 31.5), (51, 32.5), (52, 32.5), (53, 33.5), (54, 33.5))}
TURN = {True: ((0, 25), (64, 57)), False: ((32, 50), (43, 47), (64, 57))}      # row: the column where the far wall's two sides meet
SUN = 9.5                                                                     # the step of that sun
THIN = 49                                                                     # from this column on the sun on the crest is one row thin
RIM = {True: 0, False: 1.6}                                                   # rows of sun along the far wall's crest
CLOUD = {True: (), False: ((7, 57, 64), (8, 53, 64))}                         # row, first and last column; the right wall cuts it off
SHADE = (.7, 1.0, 1.3, 2.8, 3.7, 4.9)                                         # the face's left wall, from the dark behind the clock to the ground
#      bands of rock: (thickness, step up or down, how much rust)
BEDS = ((5, 0, 0), (2, -.8, 0), (4, .5, 1), (3, -.3, 0), (6, .25, 0), (2, .9, 1), (3, -.6, 0), (5, .1, 0), (3, .7, 1), (2, -.9, 0), (7, 0, 0), (3, .4, 1), (4, -.4, 0))


def beds(t):
    """The band of rock at each height t: its step and its rust."""
    ends = np.cumsum([b[0] for b in BEDS])
    i = np.clip(np.searchsorted(ends, np.mod(t, ends[-1]), side='right'), 0, len(BEDS) - 1)
    return np.array([b[1] for b in BEDS])[i], np.array([b[2] for b in BEDS])[i], np.mod(t, ends[-1]) - np.concatenate([[0], ends])[i]


def foot(x):
    """The row of the soles of somebody who walks at column x."""
    return int(round(58 - 3 * x / 57))


def rock(art, x):
    """The two walls and the sky between them, painted at columns x (the plan's own)."""
    T = Tones()
    for first, step in SKY[art]:
        T.put(YY >= first + 2.4 * (vn(x, YY * 0, 3.0, 14 + first) - .5) * (first > 0), SKYRAMP, step)
    for row, a, b in CLOUD[art]:
        T.put((YY == row) & (x >= a) & (x <= b), SKYRAMP, 9.5)
    el = np.interp(YY, *zip(*EDGE_L[art])) + 1.6 * (vn(YY, YY * 0, 2.6, 5) - .5)
    er = np.interp(YY, *zip(*EDGE_R[art])) + 1.6 * (vn(YY, YY * 0, 2.2, 9) - .5)
    turn = np.interp(YY, *zip(*TURN[art]))                                         # further on the gorge turns: the same rock on both sides, in the haze, and the sky closes where they meet
    for on, slope, more in ((x < turn, -.42, 0), (x >= turn, .55, FACET)):
        d, rust, _ = beds(YY + slope * x + 1.6 * (vn(x, YY, 6.0, 12) - .5) + 16)
        crest = np.interp(x, *zip(*VEE[art]))
        T.put(on & (YY > crest), FAR, whole(FARTONE + more + FARBED * d + .6 * rust, 2))
        T.put(on & (YY > crest) & (YY <= crest + np.where(x < THIN, 1, .5) * RIM[art]), 'gr_gorgewall', SUN)
    for on, slope, seed, sun in (((x < el), -.42, 3, 0), ((x > er), .55, 8, 1)):
        d, rust, into = beds(YY + slope * x + 2.2 * (vn(x, YY, 9.0, seed) - .5) + seed * 5)
        if art:
            base = np.interp(YY, (0, 20, 36, 56), (2.2, 2.8, 3.6, 4.4))
            s = base + d * 1.1 + rust * np.interp(YY, (0, 30), (2.6, 2.6))
        else:
            base = np.interp(YY, (0, 12, 25, 31, 40, 56), SHADE)
            k = np.interp(YY, (24, 32), (.3, 1.0))
            s = base + d * k + rust * np.interp(YY, (26, 34), (0, 2.6))
        s = s - .8 * ((into < 1) & (vn(x, YY, 5.0, seed + 1) > .5)) * np.interp(YY, (24, 32), (.3 if not art else 1, 1))
        near = (x > el - 9) if slope < 0 else (x < er + 5)
        s = np.where(near & (YY > LEDGE) & (YY < 55), np.minimum(s, 3.4 if slope < 0 else 4.4), np.where((slope < 0) & (x > el - 4) & (YY > 27), np.minimum(s, 4), s))     # the corners by the opening lie in shade
        T.put(on, 'gr_gorgewall', whole(s, 4))
    T.lift((x < el) & (x + 1.6 >= el) & (YY > 27) & (YY < 40), 1.2)
    T.lift((x > er) & (x - 1.6 <= er), .8)
    top = 14 if art else 17                                                   # high up a band of sun lies on the right wall
    T.put((x > er) & (YY < top - .8 * (x - er)) , 'gr_gorgewall', whole(np.where(beds(YY + .55 * x + 2.2 * (vn(x, YY, 9.0, 8) - .5) + 40)[0] < -.2, 7.6, 9.0 + .8 * (vn(x + YY, YY, 3.0, 40) - .5)), 2))
    return T


def ledges(T, x):
    """Two shelves of rock that jut out towards each other: a worn top, a broken front edge, a shaded underside that runs back to its wall."""
    for inside, tip, slope, seed in ((x <= TIP_L, TIP_L - x, -.42, 3), (x >= TIP_R, x - TIP_R, .55, 8)):
        depth = np.interp(tip, (0, 1, 3, 5, 7, 9, 12, 15), (1, 2, 2.6, 4, 4.2, 5.4, 6, 7.4)) + 1.4 * (vn(x, YY * 0, 2.0, seed) - .5)
        top = LEDGE - (tip > 11) - (tip > 13)
        on = inside & (tip < 17) & (YY >= top) & (YY < LEDGE + depth)
        T.put(on, 'gr_gorgewall', whole(np.interp(YY - LEDGE, (0, 2, 5), (5.4, 3.8, 2.2)) + .6 * (vn(x, YY, 2.6, seed + 2) - .5), 2))
        T.put(on & (YY == top), 'gr_gorgewall', whole(6.2 + 2.2 * vn(x, YY, 3.4, seed), 1))


def bushes(T, x, art):
    """Low green scrub that has found a crack."""
    for bx, by, k in ((18, 40, 0), (5, 36, 1), (24, 35, 2)) + (((12, 14, 0), (30, 20, 1), (60, 23, 2)) if art else ()):
        for j, row in enumerate((('..ll...', '.lggl..', 'ggdggd.', '...d.dd'), ('.l..', 'lggl', '.gdg', '..d.'), ('.....l', '..lgg.', 'lggd..'))[k]):
            for i, c in enumerate(row):
                if c != '.':
                    T.put((x == bx + i) & (YY == by + j), 'gr_cloth_green', dict(l=5.4, g=4.2, d=2.6)[c])


def ground(T, x):
    """The gravel path, the boards that carry it through the gates, the shallow stream before it and the stones in it."""
    g = 58 - 3 * x / 57
    T.put(YY > g - 3 + .8 * vn(x, YY * 0, 4.0, 3), 'gr_gravel', whole(4.8 + 1.4 * (vn(x, YY * 2, 3.0, 7) - .5), 2))
    bank = np.round(g + 1.2 + 1.6 * (vn(x, YY * 0, 5.0, 12) - .5))
    T.put(YY > bank, 'gr_canalwater', whole(4.0 + 1.0 * (vn(x * .45, YY * 2.4, 3.0, 31) - .5) + .12 * (YY - bank), 2))
    T.put((YY > bank + 1) & (vn(x * .4, YY * 3.1, 3.0, 21) > .8), 'gr_canalwater', 6)
    T.put((YY > bank) & (YY < bank + 2) & (vn(x, YY * 1.7, 2.2, 17) < .22), 'gr_gravel', 3.6)   # the bed shows through at the edge
    for cx, cy, w in ((4, 62, 3), (15, 61, 2), (26, 63, 3), (59, 61, 3), (51, 63, 2)):
        T.put((abs(x - cx) <= w - (YY < cy)) & (YY >= cy - 1) & (YY <= cy), 'gr_greystone', np.where(YY < cy, 6.4, 4.4))
    b = np.round(g)
    on = (x >= 33) & (x <= 60) & (YY >= b) & (YY <= b + 1)
    T.put(on, 'gr_dog', np.where(YY > b, 3.0, np.where(np.mod(x, 4) == 1, 4.2, 6.0)))


# ---- the walkers, facing right with their heads tipped back. s skin, S skin in shade, h hair, H hair lit, e eye, o shirt, O sleeve, p pack, P pack in shade, d near leg, D far leg, b shoe, B far shoe, c hat, C its shade, k its band
def dress(skin, step, **more):
    return {**dict(s=(skin, step), S=(skin, step - .9), n=(skin, step + .5), e=('gr_hair', .2), b=('gr_dog', 3.0), B=('gr_dog', 1.8)), **more}


WHO = {
    'tall': dress('gr_skincoffee', 4.9, h=('gr_hair', .6), o=('gr_tangerine', 4.8), O=('gr_tangerine', 3.4), p=('gr_cloth_teal', 4.0), P=('gr_cloth_teal', 2.8), d=('gr_denim', 4), D=('gr_denim', 2.8),
                  rows=['.hhhhh..', 'hhhhss..', 'hhhsesn.', '.hhsss..', '..oSs...', 'ppoOoo..', 'pPoOoo..', 'pPoOOs..', '..oooo..']),
    'woman': dress('gr_skinlight', 5.4, h=('gr_straw', 4.6), c=('gr_straw', 7), C=('gr_straw', 7.6), k=('gr_cloth_teal', 2.4), o=('gr_shirtblue', 4), O=('gr_shirtblue', 2.6), p=('gr_cloth_rust', 4.6), P=('gr_cloth_rust', 3.2), d=('gr_dryearth', 4.4), D=('gr_dryearth', 3),
                   rows=['..ccc...', '.kkkCCC.', 'CCCsss..', '.hhsesn.', '..oSss..', 'ppoOoo..', 'pPoOOs..', '.Poooo..']),
    'green': dress('gr_skinwheat', 5.4, h=('gr_hair', 2.4), c=('gr_peony', 4.4), C=('gr_peony', 3.4), o=('gr_paint_green', 5.6), O=('gr_paint_green', 4), p=('gr_cloth_yellow', 5), P=('gr_cloth_yellow', 3.6), d=('gr_denim', 4), D=('gr_denim', 2.6),
                   rows=['..cccCC.', '.cccss..', '.hhsesn.', '..hSss..', 'ppoOo...', 'pPoOs...', '.Pooo...'],
                    level=['..ccc...', '.ccccCC.', '.hhses..', '..hsssn.', 'ppoOo...', 'pPoOs...', '.Pooo...']),
    'yellow': dress('gr_skinolive', 5, h=('gr_hair', 3), H=('gr_hair', 4.2), o=('gr_cloth_yellow', 6.2), O=('gr_cloth_yellow', 4.6), p=('gr_cloth_plum', 4.4), P=('gr_cloth_plum', 3), d=('gr_cloth_teal', 3), D=('gr_cloth_teal', 2), b=('gr_cloth_white', 6.2), B=('gr_cloth_white', 4.6),
                    rows=['..hHhh..', '.hhhss..', '.hhsesn.', '..hSss..', 'ppoOo...', 'pPoOs...', '..ooo...'],
                    level=['..hHhh..', '.hhhhs..', '.hhses..', '..hsssn.', 'ppoOo...', 'pPoOs...', '..ooo...']),
    'cream': dress('gr_skinwheat', 5.6, h=('gr_hair', 9), c=('gr_honeywood', 5), C=('gr_honeywood', 6.4), k=('gr_honeywood', 1.4), o=('gr_paint_cream', 7), O=('gr_paint_cream', 5), p=('gr_boatblue', 4.4), P=('gr_boatblue', 3), d=('gr_dog', 3.6), D=('gr_dog', 2.4),
                   rows=['..cc....', '.ckkCCC.', 'CCCsss..', '..hsesn.', '..oSss..', 'ppooO...', 'pPooOOs.', '.Pooo...']),
    'plum': dress('gr_skinwheat', 5.6, h=('gr_hair', 9), H=('gr_hair', 7.8), o=('gr_cloth_plum', 4.4), O=('gr_cloth_plum', 3), p=('gr_mustard', 5), P=('gr_mustard', 3.6), d=('gr_steel', 3.4), D=('gr_steel', 2.2),
                  rows=['..hhhh..', '.hhhss..', 'Hhhsesn.', '.HHsss..', '..oSs...', 'ppoOoo..', 'pPoOOs..', '.Poooo..'],
                    level=['..hhhh..', '.hhhhs..', 'Hhhses..', '.HHsssn.', '..oSs...', 'ppoOoo..', 'pPoOOs..', '.Poooo..']),
}
#      hips, legs and shoes in the four poses of a step: near leg ahead, together, far leg ahead, together
LEGS = (['..ddd...', '..D.d...', '.BB.bb..'], ['..ddd...', '..dd....', '..bb....'], ['..ddd...', '..d.D...', '.bb.BB..'], ['..ddd...', '..dD....', '..bb....'])


def walker(T, who, x, step, flip=False, look='rows'):
    legs = LEGS[step % 4][who == 'yellow':]
    T.sprite(WHO[who][look] + list(legs), x - 3, foot(x), WHO[who], flip)
    if who == 'cream':                                                        # his stick, straight through the fist: set down with one step, lifted with the next
        up = step % 4 > 1
        for y in range(foot(x) - 6 - up, foot(x) + 1 - up):
            if y != foot(x) - 4:
                T.dot(x + 3, y, 'gr_straw', 6.8)


# ---- the goat, facing right. b coat, B coat in shade, d the dark line along back and shoulder, w belly, l far leg, k hoof, h horn, a ear, e eye, m muzzle
GOAT = dict(b=('gr_dog', 6.0), B=('gr_dog', 4.8), d=('gr_dog', 2.7), w=('gr_dog', 8), l=('gr_dog', 4.0), k=('gr_hair', 1), h=('gr_gravel', 6.4), a=('gr_dog', 4.4), e=('gr_hair', .2), m=('gr_dog', 7.4))
POSES = {
    'stand': ['......hh...', '.......hb..', '.....aabeb.', '......dbbbm', '.tddddddb..', '.bbbbbdbb..', '..bwwwbbb..', '..b.l.b.l..', '..b.l.b.l..', '..k.k.k.k..'],
    'look': ['.....hhh......', '......aahbb...', '.tddddddbbeb..', '.bbbbbdbbbbbm.', '..bwwwbbb.....', '..b.l.b.l.....', '..b.l.b.l.....', '..k.k.k.k.....'],
    'draw': ['.....hhh......', '......aahbb...', '.tddddddbbeb..', '.bbbbbdbbbbbm.', '..bwwwbbb.....', '..b.lb..l.....', '..b.lk..l.....', '..k.k...k.....'],
    'crouch': ['......hh...', '.......hb..', '.....aabeb.', '.t....dbbbm', '.dddddddb..', '.bbbbbdbb..', 'bb.lwwbbl..', '.b.l..b.l..', '.k.k..k.k..'],
    'off': ['........hh...', '.........hb..', '.......aabeb.', '........dbbbm', '....dddddb...', '..ddbbbdbbbb.', '.tbbbwwbbl.k.', '.bbbb....k...', '.b.l.........', 'b..l.........', 'k..k.........'],
    'over': ['........hh.....', '.........hb....', '.......aabeb...', '.t......dbbbm..', '..ddddddddb....', '.bbbbbbbdbbb...', 'bbbwwwwwbb.bbk.', 'b.l......ll....', 'k.k........k...'],
    'down': ['.......hh...', '........hb..', '.t....aabeb.', '.ddd...dbbbm', 'bbbddddddb..', 'bbbbbbbdbb..', 'l.l.wwwbbl..', 'k.k...b..l..', '......b..l..', '......k..k..'],
    'back': ['......hh...', '.....bh....', '....bebaa..', '...mbbbdb..', '.tddddddb..', '.bbbbbdbb..', '..bwwwbbb..', '..b.l.b.l..', '..b.l.b.l..', '..k.k.k.k..'],
}


def goat(T, pose, x, hoof, flip=False):
    """Its left column x, its lowest hoof on row `hoof`."""
    T.sprite(POSES[pose], x, hoof, GOAT, flip)


# ---- the story, in poses counted from the middle of the leap over. The line is a frieze 80 columns long that goes on by 80 in a loop; two gaps in it
ROUND = 80
PACE = ROUND / BEATS
AT = {'yellow': 51, 'cream': 27.5, 'plum': 19.5, 'tall': -5, 'woman': -13, 'green': -21}      # where each one is at pose 0
#      pose: (what it does, its left column when it faces right, row of its lowest hoof, facing left)
LEAPS = {0: ('over', 39, 36, 0), 1: ('down', 47, 38, 0), 2: ('crouch', 51, 38, 0), 3: ('stand', 51, 38, 0), 5: ('back', 51, 38, 0), 8: ('stand', 51, 38, 1), 9: ('look', 49, 38, 1),
         12: ('draw', 49, 38, 1), 13: ('crouch', 51, 38, 1), 14: ('off', 47, 38, 1), 15: ('over', 39, 36, 1), 16: ('down', 35, 38, 1), 17: ('crouch', 32, 38, 1), 18: ('stand', 32, 38, 1), 20: ('back', 32, 38, 1),
         22: ('stand', 32, 38, 0), 24: ('look', 32, 38, 0), 29: ('draw', 32, 38, 0), 30: ('crouch', 32, 38, 0), 31: ('off', 34, 38, 0)}
#      the smallest one stops, turns round to the ring and looks up: pose: (column, facing left, head)
SMALLEST = {0: (52, 0, 'rows'), 1: (53, 0, 'rows'), 3: (53, 1, 'level'), 5: (53, 1, 'rows'), 7: (56, 0, 'rows'), 8: (60, 0, 'rows')}
LEVEL = {'plum': (-12, 25), 'green': (8, 32)}                                  # these two watch where they walk from this column to that one
PEBBLE = {0: 41, 1: 46, 2: 54}                                                # row of the pebble as it falls
DROP = 43
START = 0


def where(who, p):
    """The column of a walker at pose p, which way they face and how they hold their head; None behind the wall."""
    q = p - BEATS if p > 24 else p
    if who == 'yellow' and 0 <= q < 9:
        at, turned, look = at_pose(SMALLEST, q)
        return (at, turned, look) if at < 57 else None
    at = (AT[who] + PACE * p + 12) % ROUND - 12
    return (int(np.floor(at)), 0, 'level' if who in LEVEL and LEVEL[who][0] <= at < LEVEL[who][1] else 'rows') if at < 57 else None


def check_story():
    """Stops the build when somebody is under the goat over the gap, when the pebble passes near a walker, or when an arm is not as long as its owner's age."""
    for p in range(BEATS):
        what, gx, _, left = LEAPS[max(q for q in LEAPS if q <= p)]
        for who in AT:
            w = where(who, p)
            if w and what == 'over' and w[0] + 3 > TIP_L and w[0] - 3 < TIP_R - 2:
                raise ValueError(f'{who} is under the goat at pose {p}')
            if w and p in PEBBLE and abs(w[0] - DROP) < 8:
                raise ValueError(f'{who} is {abs(w[0] - DROP)} columns from the pebble at pose {p}')
    for who, w in WHO.items():
        for look in ('rows', 'level'):
            rows = w.get(look, ())
            n = sum(row.count('O') for row in rows) + (len(rows) > 0)
            if rows and n != {'tall': 5, 'green': 3, 'yellow': 3}.get(who, 4):
                raise ValueError(f'the arm of {who} is {n} long')


def scene(p, art):
    s, p = SHIFT[art], (p + START) % BEATS
    x = XX + s
    T = rock(art, x)
    bushes(T, x, art)
    ledges(T, x)
    ground(T, x)
    if p in PEBBLE:
        T.dot(DROP - s, PEBBLE[p], 'gr_greystone', 8.6)
    if 3 <= p < 7:                                                            # the ring it leaves
        w = (1, 2, 4, 5)[p - 3]
        T.put((abs(x - DROP) == w) & (YY == 60 - (p == 3)), 'gr_canalwater', 8.4)
        if w > 1:
            T.put((abs(x - DROP) <= w - 1) & (abs(YY - 60) == 1), 'gr_canalwater', 7.4)
    for i, who in enumerate(AT):
        w = where(who, p)
        if w and w[0] - s > -2:                                               # whole or nearly so, never a sliver
            walker(T, who, w[0] - s, 1 if who == 'yellow' and 0 <= p < 7 else p + i, w[1], w[2])
    right = x > np.interp(YY, *zip(*EDGE_R[art])) + 1                         # the right wall stands in front of whoever has gone through
    R = rock(art, x)
    bushes(R, x, art)
    ledges(R, x)
    m = right & (YY < 58) & (YY > 40)
    im = np.zeros((N, N, 3))
    T.lay(im)
    over = np.zeros((N, N, 3))
    R.lay(over)
    im[m] = over[m]
    G = Tones()
    what, gx, hoof, left = at_pose(LEAPS, p)
    goat(G, what, gx - s, hoof, left)
    G.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the narrowest place')


if __name__ == '__main__':
    check_story()
    skies = {'the wall in shade': [(y, pk.shade('gr_gorgewall', s)) for y, s in ((0, .8), (25, 1.7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
