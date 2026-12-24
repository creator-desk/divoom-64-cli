"""snake-alley-snow: a postal worker plods round every bend of a snowy brick lane while the dog hops straight up the banks and is always there first; Iowa, held for 2029, previewed on 6 February 2029, on a 64x64 LED panel.

The picture. Snake Alley in Burlington, early dusk after fresh snow. We stand at the foot and look up the hill. One brick lane winds up it in five half turns between two quarter turns, wide near us and narrow at the crest, red brick showing in the trodden tracks and along kerbs of pale stone. Between the bends lie snowy banks with a few clipped bushes, blue at their feet and light along their shoulders. Three lamps are on (two on the face), and a window here and there. To the right the hill falls away, and beyond the roofs of the lower town lies the Mississippi, wide and pale, with low bluffs on the far side.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Somebody in a slate-blue parka and a pear-green hat, with a big mustard satchel full of letters, follows the lane step by step round its bends. The dog does not: it leaps straight up over the banks, sits down two bends higher and falls asleep there. The worker looks at the bends still to come, looks at the dog, and tries the short cut too: one boot on the bank, then the other. The bank is too slippery. The worker sits down on the satchel and rides the lane down again, round the bend, all the way to where they had started.

How the loop closes. In the open: the ride goes back over the same bricks the walk came up by. Meanwhile the dog has run straight down over the banks, and is there first again, waiting. The worker gets up and sets off along the lane, the dog straight up the bank. Nobody leaves the picture. Frame 0 is taken from the middle of the tale, with the dog in mid-leap (START).

The face. The same hill, flatter, wholly below row 27; clock and date stand on plain dusk blue in the light text pair, and nothing changes at x 10-54 above row 28. The slope is so flat there that six runs would merge, so it shows the lower four, with three half turns between them; the rest lies beyond the crest, where the lane goes over the brow. The lane is drawn as an even ribbon (band in PLAN), with a kerb of one pixel on both sides and snowy banks between the runs. The worker turns back a little sooner than in the art version.

Facts. The lane has five half curves and two quarter curves over 275 feet and rises 58.3 feet on the way, a grade of about 21 per cent; it was laid in 1894 in brick of blue clay with curved kerbs of limestone, and is one-way, downhill (Greater Burlington Partnership, page on Snake Alley; Wikipedia, Snake Alley). The kerbs were cut to fit the curves and the grade (National Register nomination of the district). It is open to traffic at all hours except in bad winter weather (Radio Iowa, 20 October 2016).

Sizes. In the art version the lane's middle line is 12.7 times as long as the gap between two runs. If that line is the 275 feet, the gap is 6.6 m, the lane 4.4 m wide, and the scale 4.3 px to the metre at the foot and 2.2 at the crest; the width is worked out from the drawing, not from a source. The near lamp is 17 rows, about 4 m. The worker is 21 rows with the hat, about 11 px to the metre, and so three times too large for the lane; at its own scale the worker would be six rows and the letters nothing. The dog is 9 rows sitting, 13 long.

Where it departs from them. The figures' size. The lane is steeper to the eye than its real grade and the hill has no houses beside it. The face leaves out the two upper runs. Two of the six runs are walked, not all: at a walking pace the whole lane would take more than one loop. No source was found for the lamps, their number or their shape, nor for the river as seen past the lane: both are arranged. The houses, the bushes and the lower town are invented, and nothing carries a badge, a stripe or a word.

Set here for the series: the ramps ia_lampdusk (light text pair proven, steps 0.7-2.4 behind the text), ia_duskriver, ia_slatecoat, ia_pearhat, ia_mailbag, ia_browndog; `course`, `to_panel`, `slope`, `lane` and `where` (a winding way on a slope in perspective, with its courses and kerbs), `banks`, `shrubs`, `houses`, `lamps`, `glow`, `worker` with `HEAD`, `COAT`, `LEGS` and `SEAT`, `dog` with `DOG`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snake-alley-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Snake Alley", "category": "creative",
        "description": "Fresh snow on Snake Alley in Burlington, Iowa: a brick lane in tight curves, too slippery for cars, with the lamps on and the Mississippi beyond. A postal worker plods round every bend while the dog hops straight up the banks and is always there first. "
                       "#iowa #snow #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_lampdusk': pk.make_ramp(['#0E2048', '#1A3E6C', '#37678F', '#7E96AE', '#CDB2B0', '#F6D6B4']),
    'ia_duskriver': pk.make_ramp(['#1E3E66', '#3E6A90', '#6E98B4', '#A6BEC8', '#D8D2C8', '#F8E6CC']),
    'ia_slatecoat': pk.make_ramp(['#10142C', '#242E50', '#3C5078', '#6484A6', '#A2BCC8', '#E4ECE6']),
    'ia_pearhat': pk.make_ramp(['#1E3030', '#44642C', '#84A02E', '#BCD044', '#E2EC8C', '#FAFCDA']),
    'ia_mailbag': pk.make_ramp(['#3A1E26', '#7A4A22', '#BE8420', '#E8B63A', '#FADA7C', '#FFF4CC']),
    'ia_browndog': pk.make_ramp(['#160C18', '#34201E', '#5E3A28', '#966444', '#D4B490', '#FAF0DC']),
    # ---- from the opener, from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'ia_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'ia_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ia_prairiesnow': pk.make_ramp(['#383E78', '#5C64A2', '#8A8CC2', '#BBB1CE', '#F0CCB8', '#FFECD0']),
    'ia_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'ia_torch': pk.make_ramp(['#3A3054', '#74566A', '#BA8662', '#ECBC78', '#FCE4AC', '#FFF9E4']),
    'ia_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
})
# drawn in quarter steps
FINE = ('ia_lampdusk', 'ia_duskriver', 'ia_prairiesnow', 'ia_torch',)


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# The alley lies on a slope measured in lengths of one bend: v up the hill, u across it. top, wide, far: the row where the slope would end, the rows and the bends that set how it shrinks with distance;
# mid: the column of its middle at the foot, lean: columns it drifts for each bend up, px: columns to one length at the foot; swing: degrees its heading swings; bends: runs of the lane that are seen;
# band: only where the slope is too flat for a lane drawn in its own perspective: half the lane's columns in a bend, half its rows in a run, and the share it loses with each bend; crest: the hill's outline; hor: the far shore; town: where the lower town begins
PLAN = {
    True: dict(top=-58.0, wide=115.0, far=8.9, mid=28.5, lean=-1.2, px=24.5, swing=84, foot=1, bends=6,
               crest=[(0, 10), (10, 10.6), (20, 11.4), (31, 12), (40, 14.5), (47, 20), (54, 26.5), (63, 31)], hor=14,
               sky=[(0, .9), (5, 2.0), (9, 3.9), (13, 7.0)]),
    False: dict(top=-88.0, wide=148.0, far=16.0, mid=30.0, lean=-1.0, px=32.0, swing=80, foot=1, bends=4, band=(5.0, 2.9, .12),
                crest=[(0, 28), (8, 28.6), (18, 29.4), (30, 29.6), (41, 30), (47, 32.6), (54, 38), (63, 42)], hor=31,
                sky=[(0, .7), (12, 1.3), (24, 2.4), (27, 3.8), (31, 7.4)]),
}
LANE = .33                                                                     # half the lane's width in the same lengths


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


# ---- the lane: a quarter turn out of the street below, the runs with a half turn between each two, a quarter turn at the top
def course(art):
    """The middle of the lane as many points (u, v), from the foot to the top. Its heading swings from side to side as evenly as a river's: straight up at every bend, `swing` degrees off that in the middle of every run."""
    swing, bends = PLAN[art]['swing'], PLAN[art]['bends']
    t = np.linspace(0, bends, bends * 60 + 1)
    turn = -np.radians(swing) * np.sin(np.pi * t)
    du, dv = np.sin(turn), np.cos(turn)
    u, v = (np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2)]) for d in (du, dv))
    size = bends / v[-1]
    u, v = u * size, v * size - .5
    u -= (u.max() + u.min()) / 2
    foot, head = np.linspace(-.7, 0, 20)[:-1], np.linspace(0, .7, 20)[1:]
    return np.stack([np.concatenate([np.full(19, u[0]), u, np.full(19, u[-1])]), np.concatenate([v[0] + foot, v, v[-1] + head])], 1)


def to_panel(art, u, v):
    """Column and row of a point of the slope, and the columns to one length there."""
    P = PLAN[art]
    s = P['px'] * P['far'] / (v + P['far'])
    return P['mid'] + P['lean'] * v + u * s, P['top'] + P['wide'] * P['far'] / (v + P['far']), s


def slope(art):
    """Every pixel of the hill as (u, v)."""
    P = PLAN[art]
    v = P['wide'] * P['far'] / np.maximum(YY - P['top'], 1) - P['far']
    s = P['px'] * P['far'] / np.maximum(v + P['far'], .5)
    return (XX - P['mid'] - P['lean'] * v) / s, v


def lane(art):
    """For every pixel: how far from the lane's middle (in half widths), how far along it, and how far up the hill."""
    c = course(art)
    along = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
    u, v = slope(art)
    d = np.hypot(u[..., None] - c[:, 0], v[..., None] - c[:, 1])
    if 'band' in PLAN[art]:                                                    # an even ribbon on the panel itself
        rx, ry, less = PLAN[art]['band']
        x, y, _ = to_panel(art, c[:, 0], c[:, 1])
        k = 1 - less * c[:, 1]
        d = np.hypot((XX[..., None] - x) / (rx * k), (YY[..., None] - y) / (ry * k)) * LANE
    i = d.argmin(-1)
    return d.min(-1) / LANE, along[i], v


def hill(art):
    P = PLAN[art]
    x, y = zip(*P['crest'])
    return YY >= np.round(np.interp(XX, x, y))


def far_land(T, art):
    """Sky, the far shore with its low bluffs, the wide river, and the roofs of the lower town."""
    P = PLAN[art]
    H = P['hor']
    T.put(YY < 64, 'ia_lampdusk', whole(sky_steps(P['sky'], YY), 4))
    bluff = H - 1.6 - 1.2 * np.sin(XX / 6.5 + 1.0) - .7 * np.sin(XX / 2.9)
    T.put((YY >= np.round(bluff)) & (YY <= H), 'ia_hillside', 4.4)
    T.put((YY == H) , 'ia_hillside', 3.6)
    d = YY - H
    T.put(YY > H, 'ia_duskriver', whole(5.4 - .15 * d, 4))
    ripple = vn(XX / 5.0, YY * 1.0, 1.0, 5)
    T.lift((YY > H + 1) & (ripple > .66), .9)
    T.lift((YY > H + 2) & (ripple < .24), -.9)
    for x, foot, flip in TOWN[art]:                                            # snowy roofs of the lower town
        T.sprite(COTTAGE, x, foot, dict(BUILT, l=BUILT['w']) if flip else BUILT, flip)


TOWN = {True: [(50, 26, False), (57, 30, True)], False: [(48, 38, False), (56, 42, True)]}
# at the crest, the houses of the street above, drawn by hand: s, S snow, w wall, W its lit side, l a lamplit window, c chimney
VILLA = ['..........cc...',
         '....SSSSSSccS..',
         '...SSSSSSSSSSS.',
         '..sSSSSSSSSSSSs',
         '.sssssssssssss.',
         '..wwwwwwwwwwww.',
         '..wwwwwwwwllww.',
         '..wwwwwwwwllww.',
         '..wwwwwwwwwwww.']
COTTAGE = ['....SS...',
           '..SSSSSS.',
           '.sSSSSSSs',
           '.wwwwwww.',
           '.wwwllww.',
           '.wwwwwww.']
HOUSES = {True: [(-3, 11, VILLA), (14, 12, COTTAGE)], False: [(-4, 30, COTTAGE)]}
BUILT = dict(s=('ia_prairiesnow', 4.4), S=('ia_prairiesnow', 5.4), w=('ia_brickshade', 2.6), l=('ia_lamp', 6.6), c=('ia_brickshade', 3.6))


def houses(T, art):
    for x, foot, rows in HOUSES[art]:
        T.sprite(rows, x, foot, BUILT)


def banks(T, art):
    """The hill under fresh snow: each bank lit along its shoulder and blue where it falls to the lane below."""
    on = hill(art)
    q, along, v = lane(art)
    st = 1.93 - .03 * v + .5 * (vn(XX / 7.0, YY / 3.0, 1.0, 21) - .5)
    T.put(on, 'ia_prairiesnow', whole(st, 4))
    road = (q <= 1) & on
    for i, k in ((1, -1.0), (2, -.5)):                                     # the foot of a bank, just beyond the lane
        T.lift(on & ~road & shifted(road, 0, -i), k)
    T.lift(on & ~road & shifted(road, 0, 1), 1.5)                              # the shoulder on this side of it
    T.lift(on & ~shifted(on, 0, 1) & ~road, 1.7)
    way = road if art else q <= 1                                              # on the face it runs on over the crest
    edge = road & ~(shifted(way, 0, 1) & shifted(way, 0, -1) & shifted(way, 1, 0) & shifted(way, -1, 0))
    bed = road & ~edge
    row = np.floor(along * (9.0 if art else 8.0)).astype(int)                  # courses of brick, square to the way the lane runs
    T.put(road, 'ia_brick', whole(4.2 - .1 * v + np.where(row % 2 == 0, .45, -.45), 2))
    film = vn(XX / 3.2, YY / 1.3, 1.0, 33)
    ridge = bed & (np.abs(q) < .22) & (film > .34) & (v < (3.6 if art else 2.6))
    if not art:
        ridge &= shifted(ridge, 1, 0) | shifted(ridge, -1, 0)                  # no single flakes
    T.put(ridge, 'ia_prairiesnow', 3.6)   # a ridge of snow between two trodden tracks
    T.put(bed & (film > .84) & art, 'ia_prairiesnow', 3.7)
    T.put(edge, 'ia_drystone', whole(4.6 - .05 * v, 2))                         # kerbs of pale stone, the far one in the shade of its bank
    T.lift(edge & shifted(road, 0, 1) & ~shifted(road, 0, -1), 1.6)


def shrubs(T, art):
    """What is planted on the banks: low clipped bushes under cushions of snow."""
    for x, y in SHRUBS[art]:
        T.sprite(['..SSS..', '.SSSSSs', '.kkSkkk', '.kkkkkk'], x, y, dict(S=('ia_prairiesnow', 5.4), s=('ia_prairiesnow', 4.2), k=('ia_cedar', 2.8)))


SHRUBS = {True: [(31, 52), (20, 42), (0, 59)], False: [(30, 57), (0, 60)]}
LAMPS = {True: [(57, 45, 17), (3, 32, 13), (25, 12, 8)], False: [(58, 55, 14), (3, 45, 12)]}


def lamps(T, art):
    for x, foot, tall in LAMPS[art]:
        T.put(box(x, foot - tall + 4, x, foot), 'ia_iron', 1.0)
        T.put(box(x - 1, foot, x + 1, foot), 'ia_iron', 1.0)
        r = 2 if tall > 14 else 1
        T.put(disc(x, foot - tall + 2, r + .4) <= 1 if r > 1 else box(x - 1, foot - tall + 1, x + 1, foot - tall + 3), 'ia_lamp', 8.6)
        T.put(box(x - 1, foot - tall - (r > 1), x + 1, foot - tall - (r > 1)), 'ia_iron', 1.4)
        T.put(box(x - 1, foot - tall - 1 - (r > 1), x + 1, foot - tall - 1 - (r > 1)), 'ia_prairiesnow', 5.8)


def disc(x, y, r):
    return np.hypot(XX - x, YY - y) / r


def glow(im, T, art):
    """The lamps' light: flat warm pools on the snow and a small halo."""
    snow_ = T.isa('ia_prairiesnow')
    for x, foot, tall in LAMPS[art]:
        a = np.clip(1.25 - 1.25 * np.hypot((XX - x) / (tall * 1.05), (YY - foot - 1) / (tall * .5)), 0, 1)
        k = whole(a, 6) * np.where(snow_, .8, np.where(T.isa('ia_browndog'), .08, .25))
        warm = colours('ia_torch', whole(np.clip(1.8 + .7 * T.step + 1.9 * a, 0, 9.4), 4))
        h = np.clip(1 - np.hypot(XX - x, YY - foot + tall - 2) / 5.0, 0, 1) * .5 * (T.name != T.index('ia_lamp'))
        k = np.maximum(k, h)
        for i in range(3):
            im[..., i] += (warm[..., i] - im[..., i]) * k


# ---- the postal worker, drawn by hand looking right
INK = dict(h=('ia_pearhat', 4.0), H=('ia_pearhat', 5.2), b=('ia_pearhat', 6.4), r=('ia_pearhat', 5.4), q=('ia_wool', 7.6), k=('ia_hair', .8), s=('ia_skin', 4.6), S=('ia_skin', 5.4), n=('ia_skin', 6.0), d=('ia_skin', 3.8), m=('ia_skin', 2.6), e=('ia_hair', 0),
           c=('ia_slatecoat', 4.8), C=('ia_slatecoat', 6.0), D=('ia_slatecoat', 3.2), y=('ia_mailbag', 5.0), Y=('ia_mailbag', 7.0), g=('ia_mailbag', 2.6), w=('ia_wool', 9.4),
           p=('ia_cloth_plum', 3.2), P=('ia_cloth_plum', 2.0), o=('ia_iron', 1.0), M=('ia_cloth_red', 5.6))
HEAD = ['...qq...',
        '...qq...',
        '..hhHH..',
        '.hhhhHH.',
        '.rbbbbr.',
        '.kkssSS.',
        '.kksseS.',
        '.kssssSn',
        '..sssmS.',
        '..ssssS.']
COAT = ['...Dssd...',
        '..ccyccC..',
        '.wwcyyccC.',
        'YYYYYyDcC.',
        'yyyyyyDcC.',
        'ygggyyDMM.',
        'yyyyyycMM.']
LEGS = {'a': ['..cccccc..',
              '..ppppp...',
              '..pp.pp...',
              '.PP...pp..',
              '.oo...ooo.'],
        'b': ['..cccccc..',
              '..ppppp...',
              '...ppp....',
              '...Ppp....',
              '...oooo...'],
        's': ['..cccccc..',
              '..ppppp...',
              '..PP.pp...',
              '..PP.pp...',
              '..oo.ooo..'],
        'climb': ['..cccccpp.',
                  '..pppppppp',
                  '..PP...ppo',
                  '..PP...oo.',
                  '..ooo.....']}
SEAT = ['...Dssd......',
        '..ccyccC.....',
        '.cccyycDC....',
        '.ccccyyDCMMoo',
        '.ccccppccMMpo',
        'YYYYYYppppppo',
        'yygggyyypp...',
        '.yyyyyyy.....']


def where(art, s):
    """A place on the lane: column and row at s lengths along it."""
    c = course(art)
    along = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
    return to_panel(art, np.interp(s, along, c[:, 0]), np.interp(s, along, c[:, 1]))[:2]


def head(T, x, y, flip):
    """The head, its lowest row at y; where the front of the face runs over bricks they are dark for one pixel, so that skin and brick stay apart."""
    brick = T.isa('ia_brick')
    for j, i in ((-4, 7), (-3, 7), (-2, 8), (-1, 7), (0, 7)):
        a, b = x + (7 - i if flip else i), y + j
        if 0 <= a < N and 0 <= b < N and brick[b, a]:
            T.dot(a, b, 'ia_brick', 2.2)
    T.sprite(HEAD, x, y, INK, flip)


def worker(T, art, p):
    s, way, act = at_pose(WORKER, p)
    x, y = where(art, s if art else 1.3 + .88 * (s - 1.3))                     # on the face the worker turns back a little sooner, clear of the lane's upper end
    x, y = int(round(x)), int(round(y)) + PLAN[art]['foot']
    flip = way < 0
    if act in ('ride', 'slip'):
        x0, y = x - (7 if flip else 5), y - (3 if act == 'slip' else 0)
        T.sprite(SEAT, x0, y, INK, flip)
        head(T, x0 + (4 if flip else 1), y - 8, flip)
        if act == 'ride' and p > 21 and p < 28:                                # snow thrown up behind
            for i, j in ((-1, 0), (-2, -1), (-3, 0))[:2 + p % 2]:
                T.dot(x0 + (12 - i if flip else i), y + j, 'ia_prairiesnow', 5.6)
        return
    k = {'climb1': 1, 'climb2': 2}.get(act, 0)                                 # up on the bank after all
    x, y = x + 1 * k * way, y - 2 * k + (k == 2 and not art)
    up = 1 if act == 'b' else 0
    x0 = x - 5 if not flip else x - 4
    T.sprite(LEGS['climb' if k else act if act in 'ab' else 's'], x0, y, INK, flip)
    T.sprite(COAT, x0, y - 5 + up, INK, flip)
    head(T, x0 + 1, y - 11 + up, flip != (act == 'back'))


# ---- the dog, drawn by hand looking right
FUR = dict(b=('ia_browndog', 3.2), B=('ia_browndog', 4.6), d=('ia_browndog', 1.6), w=('ia_browndog', 9.4), W=('ia_browndog', 7.8), n=('ia_browndog', 0), e=('ia_browndog', 0), r=('ia_cloth_teal', 5.6), t=('ia_browndog', 3.6))
DOG = {'run': ['t.......BBb..',
               'tt.....dbbeb.',
               '.tBBBBBdbbwwn',
               '..bbbbbbrrw..',
               '..bbbbbbww...',
               '.bb.....bb...',
               'bb.......ww..'],
       'hop': ['tt......BBb..',
               '.t.....dbbeb.',
               '.tBBBBBdbbwwn',
               '..bbbbbbrrw..',
               '..bbbbbbww...',
               '...bb.bb.....',
               '...ww.ww.....'],
       'sit': ['...BBb...',
               '..dbbeb..',
               '..dbbbwwn',
               '...rrrw..',
               '...Bbww..',
               '..Bbbww..',
               '..bbbbw..',
               't.bbbBb..',
               'ttbbbbww.'],
       'wag': ['...BBb...',
               '..dbbeb..',
               '..dbbbwwn',
               '...rrrw..',
               '...Bbww..',
               't.Bbbww..',
               'ttbbbbw..',
               '.tbbbBb..',
               '..bbbbww.'],
       'lie': ['.......BBb..',
               '......dbbeb.',
               '..BBBBdbbwwn',
               '.bbbbbbrrw..',
               'ttbbbbbwwww.'],
       'sleep': ['..BBBB..BB..',
                 '.bbbbbBbbbb.',
                 'tbbbbbdbBbww',
                 'ttbbbbdwwwwn'],
       'leap': ['.........BBb..',
                '........dbbeb.',
                '...BBBBBdbbwwn',
                '..bbbbbbbrrw..',
                'ttbbbbbbbwwbb.',
                't.bbbb....wwbb',
                '.bb.........ww',
                'ww............']}
# foot rows of the dog's stations: the first run of the lane, the bank above it, the second run and so on
ROWS = {True: dict(one=61, bank=53, two=46, bank2=40, three=36, bank3=31, four=27), False: dict(one=62, bank=57, two=53, bank2=48, three=45, bank3=41, four=38)}


def dog(T, art, p):
    x, level, way, act = at_pose(DOGS if art else DOGS_FACE, p)
    T.sprite(DOG[act], x, ROWS[art][level], FUR, way < 0)


# the tale, by pose. Worker: how far along the lane, way, what they do; dog: left column, station, way, what it does
WORKER = {k: (1.3 + .17 * k, -1 if 1.3 + .17 * k < 2.55 else 1, 'ab'[k % 2]) for k in range(15)}
WORKER.update({15: (3.85, 1, 's'), 16: (3.85, 1, 'back'), 18: (3.85, -1, 'climb1'), 19: (3.85, -1, 'climb2'), 20: (3.85, -1, 'slip')})
WORKER.update({21 + k: (3.85 - .364 * k, -1 if k < 4 else 1, 'ride') for k in range(8)})
WORKER.update({30: (1.3, 1, 's'), 31: (1.3, -1, 's')})
DOGS = {0: (43, 'two', -1, 'sit'), 2: (43, 'two', -1, 'wag'), 4: (32, 'two', -1, 'run'), 5: (30, 'two', -1, 'sit'), 7: (30, 'two', -1, 'wag'), 9: (30, 'two', -1, 'sit'), 10: (31, 'two', 1, 'run'), 11: (34, 'bank2', 1, 'leap'), 12: (37, 'three', 1, 'run'),
        13: (29, 'bank3', -1, 'leap'), 14: (22, 'four', -1, 'run'), 15: (16, 'four', 1, 'sit'), 16: (16, 'four', 1, 'lie'), 17: (16, 'four', 1, 'sleep'), 20: (16, 'four', 1, 'lie'), 22: (22, 'four', 1, 'run'), 23: (31, 'bank3', 1, 'hop'), 24: (37, 'three', 1, 'run'),
        25: (43, 'bank', 1, 'hop'), 26: (47, 'one', 1, 'run'), 27: (47, 'one', -1, 'sit'), 28: (47, 'one', -1, 'wag'), 30: (45, 'bank', -1, 'leap'), 31: (43, 'two', -1, 'run')}
DOGS_FACE = DOGS | {13: (41, 'bank3', -1, 'leap'), 14: (12, 'four', -1, 'run'), 22: (10, 'four', 1, 'run')}  # the runs lie closer there: these three keep clear of the worker's head
START = 11                                                                    # the picture begins in the middle of the tale, with the dog in mid-leap


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        far_land(T, art)
        houses(T, art)
        banks(T, art)
        shrubs(T, art)
        lamps(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p = (p + START) % BEATS
    T = still(art)
    dog(T, art, p)
    worker(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    glow(im, T, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'snake alley')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('ia_lampdusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
