"""dry-falls-behind: from the path behind Dry Falls near Highlands the Cullasaja River is a bright curtain with a green gorge behind it, and two walkers in raincoats find out what a hand in the water does to the other one; for the North Carolina series, 6 April 2029, on a 64x64 LED panel.

The picture. We stand deep in the hollow and look out. Overhead hangs dark warm rock in thick beds that step up toward the right. From its lip the river falls, from one edge of the picture to the other: strands of unlike width that lean a little and run whole from lip to foot, except that the sheet is thin behind the two heads; fullest where they leave the rock and toward both edges of the picture. The day is clear, but the water hangs in bright shade: a green-grey film, strands of pale mint, and near-white kept for the middle of the three strongest, for the near strand and for the drops that fly. Where they strike below, the spray stands up behind the rail in uneven heaps. Through the water, and wavering with it, one sees sky light, a far slope in its first green, dark hemlocks and the rhododendrons at the foot. Between us and the water runs the wet path with a slim rail along its outer edge, and on it stand a man in a sky blue raincoat, dark brown, bald but for a short grey fringe at the back, and a woman in a yellow one, white-haired, tan, both with their hoods back. One strand, nearer than the rest, comes down between the two in lengths with gaps between them, and splashes on the path.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). They walk in along the path, she ahead. He stops at the near strand and puts a hand in it. The water breaks on the hand and goes on past the finger tips in a bow, and she, who turns to see what he is up to, gets it in the face. He takes the hand back and laughs. She drips, bows her head into the yellow sleeve and wipes her cheek with it, then her chin, looks at him, walks back to the strand and puts her own hand in from the other side. Now it is his face, and her laugh. He steps back out of it and shakes his head like a dog, so that the drops fly to both sides.

How the loop closes. His steps back have brought him to where he came from, her steps to the strand have done the same for her; the drops have been shaken and wiped off, and the strand falls to the path again as soon as no hand is in it. She turns round and walks on along the path, he follows, and there is the strand. The picture opens on the first splash.

The face. The rock overhead carries clock and date with the light text pair; nothing moves above row 28 in the columns of the text, and stronger seams stand only beside it. People, rail and water are below, in the size they have on the art version, which is the same drawing six rows higher under a roof that is higher still, with more falling water and more of the wet path in front.

Facts. From pages that were read: Wikipedia on Dry Falls gives 75 feet, 23 m, and in its table 65 or 80 feet, on the Cullasaja River in the Nantahala National Forest, over an overhanging bluff, with a shelter in the rock behind the fall that stays dry when the river is low; Southeast Waterfalls gives 75 feet, a paved trail that runs behind the fall and round to its far side, handrails, and spray that will probably wet whoever goes there; NC Tripping gives 75 feet, a paved trail and a cliff that juts out. As a search engine quotes them, not read in full: the Forest Service's page has 75 feet; the U.S. Geological Survey's bedrock map of the river's headwaters, upstream, has gneiss, schist and amphibolite. No source was found that names the rock of this ledge; it is drawn as banded gneiss for that reason only. The Forest Service calls the great rhododendron an evergreen shrub of stream banks and coves in the southern Appalachians, much of it under hemlock, and one of its papers quotes the old rule that spring comes a day later with every 30 m of height. No source was found for the state of the leaves in this gorge in early April; that the hardwoods show only a first haze of green there is concluded from the rule and from the height of Highlands.

Sizes, at some 10.3 px to the metre. The man is 18 px high, 1.75 m, the woman 17 px, 1.65 m, a third of it legs; their heads are large for that, 7 and 6 px without the neck, so that eye, nose, mouth and chin each have a row. The strand in front is 1 to 3 px wide, 0.1 to 0.3 m.

Where it departs from them. The fall is far smaller than life: 23 m would be 237 px, and only its first 2.6 m are in view on the face, 27 px, and 3.4 m on the art version, 35 px. The roof hangs lower than a visitor would like, for the clock's sake. The rail stands at the walkers' hips and is 5 px, half a metre, about half of what it would be, so that it crosses neither hands nor faces. A strand that comes down so near the rail, within reach of a hand, is our own, and so is how neatly the water jumps from hand to face. People and place are drawn from no photograph and copy no real person.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dry-falls-behind'
FRAMES, SPEED = 48, 200
META = {"title": "Behind the Falls", "category": "nature",
        "description": "Early April near Highlands, North Carolina. The path goes in under the rock, and there the whole Cullasaja River comes down in front of you as a bright curtain, with the green gorge wavering behind it. Two walkers in raincoats have stopped inside. One holds a hand in the water to see what happens, and the other finds out. Then it is the other one's turn. "
                       "#northcarolina #waterfall #dryfalls #hiking #pixelart"}
# the series' text pair for deep shade
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'nc_hollowrock': pk.make_ramp(['#12141C', '#28282E', '#484442', '#766A5A', '#B2A284', '#EEE2C2']),
    'nc_innerfall': pk.make_ramp(['#1E4A4C', '#3E7E78', '#78B0A0', '#B0D6C2', '#DEF0E0', '#FDFFF6']),
    'nc_shadefall': pk.make_ramp(['#20484A', '#447E76', '#7EB2A0', '#B6D8C2', '#E2F2E0', '#FDFFF6']),
    'nc_rampleaf': pk.make_ramp(['#12402C', '#22703A', '#4CA04A', '#8CC86A', '#C8E8A4', '#F6FEE4']),
    'nc_skinwalnut': pk.make_ramp(['#1C1018', '#42241F', '#70432C', '#A06C46', '#D0A074', '#F6DAB6']),
    'nc_coatblue': pk.make_ramp(['#1A2C5C', '#2C5CA0', '#3E8FD8', '#78BEF2', '#BCE2FA', '#F4FCFF']),
    'nc_wetgneiss': pk.make_ramp(['#16121A', '#342828', '#5C463C', '#907054', '#C6A67C', '#F4E4BE']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'nc_hemlockdark': pk.make_ramp(['#0A1C22', '#1A3A38', '#345E4E', '#648A6C', '#A2BC9C', '#E2ECD8']),
    'nc_wingyellow': pk.make_ramp(['#4E2E16', '#9A6414', '#DC9E1C', '#FACA3C', '#FFE888', '#FFFBDC']),
    'nc_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nc_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('nc_hollowrock',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. Rows are those of the face; the art version stands UP rows higher and its roof is thinner still
UP = {True: 6, False: 0}
START = 10                                                                    # the pose of the story that opens the loop
FOOT, EDGE, BAR = 58, 56, 52                                                  # the row of the boots, the outer edge of the path, the hand rail
ROPE = 32                                                                     # column of the near strand
LIP = {False: ((0, 31), (6, 31), (13, 30), (22, 30), (31, 29), (41, 29), (47, 28), (53, 28), (57, 25), (63, 23)),
       True: ((0, 20), (6, 20), (13, 18), (22, 17), (31, 15), (41, 14), (47, 12), (53, 11), (57, 8), (63, 6))}


def lip(art):
    """The row of the roof's lower edge at each column: long uneven steps."""
    return np.round(np.interp(np.floor(XX / 4) * 4, *zip(*LIP[art])))


# ---- the gorge and the water before it. Bright shade: the art version, which holds more water, is a step deeper than the face
SKY = {False: (6.6, 5.8, 5.0), True: (4.6, 4.0, 3.6)}                          # the sky light in the gorge at rows 16, 30 and 37
WATER = {False: (5.2, 6.4, 7.4, 8.0), True: (4.0, 5.2, 6.3, 6.7)}              # the tone of the water where it is a film, thin, dense and whole
CORES = (1, 4, 8)                                                             # the strongest strands, the only ones with near-white in the middle


def gorge(p, art):
    """What stands beyond the water: sky light above, a far slope in first leaf, hemlocks that stay green, rhododendron at the foot. It wavers sideways by a pixel, one part after another."""
    y = YY + UP[art]
    x = XX + np.round(1.1 * np.sin(2 * np.pi * (p / BEATS + np.floor(y / 4) * .27 + np.floor(XX / 9) * .19)))
    im = colours('nc_shadefall', whole(np.interp(y, (16, 30, 37), SKY[art]), 2))
    slope = y > 35 + 3 * np.sin(x / 9 + .6) + 1.5 * vn(x / 3, 0 * x, 1.0, 12)
    im[slope] = colours('nc_newleaf', whole(2.4 + 1.0 * (vn(x / 3, y / 2.4, 1.0, 13) > .55), 2))[slope]
    firs = np.zeros((N, N), bool)
    for c, top, half in ((3, 36, 5), (11, 40, 5), (18, 37, 6), (26, 41, 5), (36, 37, 5), (43, 39, 6), (51, 36, 6), (60, 38, 5)):
        firs |= (y >= top) & (np.abs(x - c) < np.minimum(.6 + (y - top) * .42 + .5 * (np.floor(y - top) % 4 > 1), half))
    im[firs] = colours('nc_hemlockdark', whole(5.0 + .7 * (vn(x / 2, y / 2, 1.0, 14) > .6), 2))[firs]
    low = y > 49 + 2.4 * np.sin(x / 4.6) + 1.5 * vn(x / 2.4, 0 * x, 1.0, 15)
    im[low] = colours('nc_rampleaf', whole(2.2 + 1.2 * (vn(x / 2.2, y / 1.7, 1.0, 16) > .55), 2))[low]
    return im


# strands of the curtain: column at the lip, column at the foot, half width, how dense; unlike in width, whole from lip to foot but where a head stands before them
STRANDS = ((-1, 1, 4.4, 1.04), (7, 8, 1.7, .96), (14, 13, 1.3, .92), (19, 20, .8, .84), (26, 24, 2.0, .96), (39, 39, 1.6, .94), (43, 45, .9, .86),
           (49, 51, 1.1, .92), (54, 55, 1.9, 1.0), (61, 61, 3.0, 1.06))
# the spray at the foot: column, reach to each side, rows it stands up, when in the loop it stands highest
PUFFS = ((1, 5, 9, .1), (9, 3, 4.5, .6), (15, 2, 2, .3), (21, 3, 6.5, .85), (27, 1, 2, .2), (33, 3, 7.5, .45), (39, 1, 2.5, .1), (44, 3, 5, .15), (52, 3, 7, .4), (60, 5, 9.5, .9))


def fallen(x, y, p, g):
    """Lengths of denser and thinner water that travel down, four rows at every second pose, some strands on the even and some on the odd ones; once round in a loop."""
    v = (y - 4 * ((p + g) // 2)) / 8.0
    y0 = np.floor(v)
    t = v - y0
    t = t * t * (3 - 2 * t)
    k = np.floor(x)
    return _hash(k, y0 % 8, 30) * (1 - t) + _hash(k, (y0 + 1) % 8, 30) * t


def density(p, art):
    """How much water there is before the gorge at each pixel, 0 to 1: a film over all, strands in it, most where it leaves the rock, spray at the foot."""
    y, top = YY + UP[art], lip(art)
    d = .40 + .12 * (_hash(XX, 0 * XX, 44) > .5)
    down = np.clip((YY - top) / (EDGE - UP[art] - top), 0, 1)
    heads = [at_pose(t, p) + 3 for t in (HE_X, SHE_X)]
    calm = np.max([np.clip((6.6 - np.abs(XX - x)) / 1.6, 0, 1) for x in heads], 0) * np.clip((y - 35) / 5, 0, 1)      # behind the heads and two columns to each side the sheet is thin
    d = d - .24 * calm
    for g, (a, b, w, s) in enumerate(STRANDS):
        c = a + (b - a) * down ** 1.4 + .5 * np.sin(y / 7 + g)
        near = np.clip(1.3 - np.abs(XX - c) / (w * (1 + .2 * down)), 0, 1)
        d = np.maximum(d, near ** .6 * (s + .28 * (fallen(XX + 5 * g, y, p, g % 2) - .5)) * (1 - .6 * calm))
    d += .30 * np.clip(1 - (YY - top) / 5, 0, 1)
    foam = 0 * d
    for c, w, h, t in PUFFS:
        foam = np.maximum(foam, h * (.8 + .2 * np.sin(2 * np.pi * (p / BEATS + t))) * np.sqrt(np.clip(1 - ((XX - c) / (w + .5)) ** 2, 0, 1)))
    d += .62 * np.clip((y - EDGE - .5 + foam + 1.6 * (_hash(XX, y, 47) - .5)) / 2.5, 0, 1)
    return np.clip(np.round(d * 10) / 10, 0, 1)


def curtain(im, d, p, art):
    """The falling water over the gorge: a green-grey film, strands of pale mint in it, and near-white only down the middle of the strongest."""
    y, top = YY + UP[art], lip(art)
    down = np.clip((YY - top) / (EDGE - UP[art] - top), 0, 1)
    s = np.interp(d, (.4, .6, .8, 1), WATER[art])
    s = s + 1.6 * (fallen(XX, YY + UP[art], p, 0) - .5) * (d >= .9) * ((XX < 7) | (XX > 56))      # toward the edges, where the water is whole, lengths of it still differ
    for g in CORES:
        a, b, _, _ = STRANDS[g]
        c = a + (b - a) * down ** 1.4 + .5 * np.sin(y / 7 + g)
        core = np.interp(y, (36, 50), (9.4, WATER[art][3])) - 1.2 * (fallen(0 * XX + g, y, p, g % 2) < .4)      # in lengths that fall, and lost in the spray below
        s = np.where((np.abs(XX - c) <= .5) & (d >= .9), np.maximum(s, core), s)
    white = colours('nc_shadefall', whole(s, 2))
    k = np.interp(d, (0, .4, .6, .8, 1), (0, .30, .55, .80, .94))[..., None]      # through the film one sees the gorge
    im[:] = im * (1 - k) + white * k


# ---- the hollow
WALL = ((0, 1.6), (12, 2.2), (25, 3.1), (31, 3.5))
SEAMS = (((0, 6), (20, 9), (44, 5), (63, 2)), ((0, 15), (17, 18), (39, 15), (63, 10)), ((0, 24), (14, 26), (35, 24), (50, 21), (63, 16)))


def roof(T, art):
    """The rock overhead: dark warm gneiss in thick beds that hang one below another, each a little lighter toward its lower edge, where light from the water reaches it."""
    top = lip(art)
    up = top - YY
    y = YY + (11 if art else 0)
    s = np.interp(y, *zip(*WALL))
    fold = 1.6 * (vn(XX / 9, 0 * XX, 1.0, 57) - .5)
    warm = np.zeros((N, N), bool)
    for k, pts in enumerate(SEAMS):
        e = y - np.round(np.interp(XX, *zip(*pts)) + fold)
        side = 1 + .9 * ((XX < 9) | (XX > 55))                                  # stronger only beside the clock
        s = s - .5 * side * (e == 0) - .25 * (e == 1) + .25 * side * ((e < 0) & (e >= -2 - 2 * vn(XX / 7, 0 * XX, 1.0, 58 + k)))
        warm |= (e < 0) & (e > -5) & (vn(XX / 10, y / 5, 1.0, 71 + k) > .42)
    s = s + .25 * (vn(XX / 6, y / 2.0, 1.0, 55) > .68)
    T.put(up > 0, 'nc_hollowrock', whole(s, 4))
    T.put((up > 0) & warm, 'nc_wetgneiss', whole(s, 4))
    under = 2.4 + 2.2 * vn(XX / 8, 0 * XX, 1.0, 51)                             # the underside of the last bed
    T.put((up > 0) & (up <= under), 'nc_wetgneiss', whole(2.2 + .5 * (vn(XX / 5, YY, 1.0, 53) > .6), 2))
    T.put((up > 0) & (np.floor(up - under) == 0), 'nc_wetgneiss', 4.4)
    T.put((up == 1) & (vn(XX / 5, 0 * XX, 1.0, 52) > .35), 'nc_wetgneiss', 5.0)


def path(T, art, d):
    """The path: wet stone, which gives back the light of the water as broken level pieces, dark toward the one who looks; both walkers' shadows lie on it toward us."""
    y = YY + UP[art]
    s = np.interp(y, (EDGE, EDGE + 2, 63, 69), (6.0, 5.0, 3.4, 2.4))
    light = np.convolve(d[48 - UP[art]], np.ones(5) / 5, 'same')
    light = light[np.clip(XX + np.round(3 * (vn(XX / 9, y, 1.0, 64) - .5)), 0, N - 1).astype(int)]
    s = s + np.interp(y, (EDGE, 63, 69), (1.6, 1.2, .5)) * (light - .5) * 2 - .4 * (vn(XX / 5, y / 1.2, 1.0, 61) > .62)
    T.put(y >= EDGE, 'nc_hollowrock', whole(s, 2))
    wet = (light > .5) & (vn(XX / 7, y / 1.1, 1.0, 62) > np.interp(y, (EDGE, 69), (.5, .86))) & (y > EDGE)
    wet &= ~np.any([np.roll(wet, (1, k), (0, 1)) for k in range(-3, 4)], 0)      # each one row high
    wet &= np.roll(wet, 1, 1) & np.roll(wet, 2, 1) | np.roll(wet, 1, 1) & np.roll(wet, -1, 1) | np.roll(wet, -1, 1) & np.roll(wet, -2, 1)      # no crumbs
    T.put(wet, 'nc_innerfall', whole(np.interp(y, (EDGE, 63, 69), (5.4, 2.6, 1.2)), 2))
    T.put(y == EDGE, 'nc_hollowrock', 7.0)


def shadow(T, x, art):
    """The shadow of a walker, who stands against the light: it falls toward us."""
    y = YY + UP[art] - FOOT
    on = (y >= 0) & (y < 5) & (np.abs(XX - x - 3) < np.array((3.6, 4.4, 3.6, 3.0, 2.2, 0))[np.clip(y, 0, 5).astype(int)])
    T.put(on, 'nc_hollowrock', whole(2.0 + .3 * y, 2))


def rail(T, art):
    u = UP[art]
    for x in (7, 28, 49):
        T.put(box(x, BAR + 1 - u, x, EDGE - u), 'nc_gatesteel', 2.0)
    T.put(box(0, BAR - u, 63, BAR - u), 'nc_gatesteel', 3.4)


# ---- the two walkers. Every state by pose of the story
HE_X = {0: 13, 1: 15, 2: 17, 3: 19, 4: 21, 5: 23, 13: 21, 14: 19, 23: 17, 25: 15, 28: 13}
SHE_X = {0: 36, 1: 38, 2: 40, 3: 41, 17: 39, 18: 37, 19: 36}
HE_LEGS = {0: 'wide', 1: 'pass', 2: 'other', 3: 'cross', 4: 'wide', 5: 'stand', 13: 'pass', 14: 'stand', 23: 'pass', 24: 'stand', 25: 'pass', 26: 'stand', 28: 'pass', 29: 'stand'}
SHE_LEGS = {0: 'wide', 1: 'pass', 2: 'other', 3: 'stand', 17: 'wide', 18: 'pass', 19: 'stand'}
HE_ARM = {0: 'hang', 6: 'half', 7: 'reach', 12: 'half', 13: 'hang'}
SHE_ARM = {0: 'hang', 13: 'cheek', 15: 'chin', 17: 'hang', 19: 'half', 20: 'reach', 24: 'half', 25: 'hang'}
HE_FACE = {0: '', 13: 'laugh', 18: '', 21: 'shut', 28: 'laugh', 31: ''}
HE_LOOKS = {0: 1, 26: -1, 28: 1}                                              # wet, he shakes his head like a dog
SHE_FACE = {0: '', 9: 'shut', 17: '', 22: 'laugh', 28: ''}
SHE_BOWS = {0: 0, 13: 1, 17: 0}                                                # head down into the sleeve
SHE_LOOKS = {0: 1, 8: -1, 29: 1}                                              # 1 to the right, -1 to the left
HITS = {0: (0, 0), 7: (1, 0), 8: (1, 1), 9: (1, 2), 10: (1, 3), 11: (1, 2), 12: (0, 0), 20: (-1, 0), 21: (-1, 1), 22: (-1, 2), 23: (-1, 3), 24: (0, 0)}   # whose hand is in the water, and how far the spray has come

# drops by pose: where the spray strikes a face, what runs off it, what he shakes off. Column, row, step
DROPS = {9: ((40, 41, 9.4), (41, 40, 9.4), (42, 39, 9)), 10: ((40, 42, 9.6), (41, 40, 9.6), (40, 38, 9), (43, 38, 9)), 11: ((40, 41, 9.4), (41, 39, 9), (44, 37, 8.6), (40, 45, 8.6)),
         12: ((40, 50, 8.6), (42, 38, 8)), 13: ((40, 53, 8.6),), 21: ((30, 43, 9.4), (29, 41, 9.4)),
         22: ((30, 42, 9.6), (29, 40, 9.6), (27, 39, 9)), 23: ((25, 43, 9.6), (24, 41, 9.4), (26, 40, 9)), 24: ((25, 46, 8.6), (22, 40, 8)),
         25: ((23, 50, 8.6),), 26: ((12, 42, 9.4), (10, 40, 9.4), (13, 39, 9), (22, 41, 9.4), (24, 43, 9)), 27: ((9, 43, 9), (11, 45, 8.6), (24, 40, 9), (26, 44, 8.6)),
         28: ((11, 41, 9.4), (9, 44, 9), (21, 40, 9.4), (24, 44, 9), (25, 47, 8.6)), 29: ((24, 50, 8.6),)}

# in profile, to the right. s skin, e eye, m mouth, q its corner, g his grey fringe, h her hair, H its shade, c hood, y Y w coat, l L legs, b B boots
HE = ['..sss..',
      '.gssss.',
      '.gsses.',
      '.gsssss',
      '..sqss.',
      '..smms.',
      '...sss.',
      '..sss..']
SHE = ['..hhhh.',
       '.hhses.',
       '.hhssss',
       '.hhqss.',
       '.hHmms.',
       '..Hsss.',
       '..sss..']
COAT = ['.c.....',
        '.cyyyy.',
        '.yyyyy.',
        '.yyyyy.',
        '.yyyyy.']
LEGS = {'stand': ['.LLLll.', '.LL.ll.', '.LL.ll.', '.LL.ll.', '.BB.bb.', '.BBBbbb'],
        'wide': ['.LLlll.', '.LL.ll.', '.LL..ll', 'LL...ll', 'BB...bb', 'BBB..bbb'],
        'pass': ['..Lll..', '..Lll..', '.LLll..', 'LL.ll..', 'BB.bb..', 'B..bbb.']}
SWAP = str.maketrans('lLbB', 'LlBb')
LEGS['other'], LEGS['cross'] = ([r.translate(SWAP) for r in LEGS[k]] for k in ('wide', 'pass'))
BONE = 2.3
ARMS = {}
# the hand from the shoulder, ahead and down
REACH = {'hang': (-.55, 3.95), 'half': (3.6, .9), 'reach': (4.55, -.5), 'cheek': (1.6, -3.1), 'chin': (1.6, -2.1)}
# the pixels of the hand from its wrist, ahead and down
PALM = ((0, 0), (1, 0), (0, 1), (1, 1))
HAND = {'hang': ((0, 0), (-1, 0), (0, 1), (-1, 1)), 'half': PALM, 'reach': PALM, 'cheek': ((0, 0), (1, 0), (1, 1)), 'chin': ((0, 0), (1, 0), (1, -1))}


def coat(who):
    skin, tone = ('nc_skinwalnut', 4.6) if who == 'he' else ('nc_skintan', 5.6)
    cloth, c = ('nc_coatblue', 5.0) if who == 'he' else ('nc_wingyellow', 5.6)
    leg = 'nc_denim' if who == 'he' else 'nc_cloth_plum'
    return dict(s=(skin, tone), q=(skin, tone), g=('nc_hollowrock', 8.0), e=('nc_hair', 0), m=(skin, tone - 1.0), h=('nc_cloth_white', 9.0), H=('nc_cloth_white', 7.4),
                c=(cloth, c - 1.4), y=(cloth, c), w=(cloth, c + 1.4), Y=(cloth, c - 2.0), l=(leg, 2.4), L=(leg, 1.2), b=('nc_hair', 3.0), B=('nc_hair', 1.6))


def joint(a, c, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def walker(T, who, x, foot, legs, how, face, f, head, bow=0):
    """One of the two: x is the first of seven columns, f and head: 1 to the right or -1 to the left."""
    C = coat(who)
    if face == 'shut':
        C['e'] = (C['s'][0], C['s'][1] - 3.0)
    low = LEGS[legs]
    top = foot - len(low) - 3                                                   # the row of the shoulders
    x1 = x if f > 0 else x - 1
    T.sprite([r.ljust(8, '.') for r in low], x1, foot, C, f < 0)
    if face == 'laugh':
        C['q'] = C['m']                                                         # the corner of the mouth goes up
    T.sprite(HE if who == 'he' else SHE, x, top - 1 + bow, C, head < 0)
    T.sprite(COAT, x, foot - len(low), C, f < 0)
    a = (x + 3 + f * (how == 'reach'), top - .5)                                # who reaches brings the shoulder forward by a column
    q = REACH[how]
    c = (a[0] + f * q[0], a[1] + q[1])
    e = joint(a, c, f)
    ARMS.setdefault(who, []).append((how, a, e, c, f))
    fore = stroke(e, c)[:-1]
    arm = stroke(a, e) + fore
    side = {'hang': (-f, 0), 'cheek': (-f, 0), 'chin': (-f, 0)}.get(how, (0, 1))      # where the sleeve has its darker edge
    for i, j in arm if side[0] else fore:
        T.dot(i + side[0], j + side[1], *C['Y'])
    for i, j in arm:
        T.dot(i, j, *C['w'])
    hx, hy = (int(np.floor(v + .5)) for v in c)
    for i, j in HAND[how]:
        T.dot(hx + f * i, hy + j, C['s'][0], C['s'][1] + .5)
    return hx, hy


def rope(T, p, art, hand):
    """The near strand, which falls inside the curtain: it comes down in lengths with gaps between them, leans and swells a little, and breaks on the path, or on a hand."""
    who, far = at_pose(HITS, p)
    u = UP[art]
    top = int(lip(art)[0, ROPE])
    end = hand[1] - 1 if who else EDGE - u
    for y in range(top, end + 1):
        r = y + u
        k = (r - 2 * p) % 32                                                    # lengths of 11 and 14 rows, thin at the ends, full in the middle, each a little to one side of the last
        g, n = (k, 14) if k < 14 else (k - 17, 11)
        if g < 0 or g >= n:
            continue
        wide = 1 + (1 < g < n - 1) + (n // 2 - 1 < g < n - 3)
        x = ROPE + (n == 11) - (g > 8)
        for i in range(wide):
            T.dot(x + (0, 1, -1)[i], y, 'nc_innerfall', (9.8, 8.4, 7.2)[i])
    if who:
        spray(T, hand, who, far)
    else:
        for x, y, k in SPLASH[p // 2 % 2]:
            T.dot(ROPE + x, FOOT - u + y, 'nc_innerfall', k)


# where the near strand meets the path: column from the strand, row from the boots, step
SPLASH = (((0, -1, 9.8), (1, -1, 9.6), (-1, -2, 9), (3, -2, 9.4), (-3, -2, 8.6), (-2, 0, 8), (-1, 0, 9), (0, 0, 9.8), (1, 0, 9.6), (3, 0, 7), (0, 1, 6.4), (1, 1, 6.8), (2, 1, 6), (3, 1, 5.4)),
          ((0, -1, 9.8), (1, -1, 9.6), (2, -2, 9.4), (-2, -3, 9), (4, -3, 8.6), (-1, 0, 9), (0, 0, 9.6), (1, 0, 9.8), (2, 0, 8.6), (-3, 0, 7), (-2, 1, 5.4), (-1, 1, 6), (0, 1, 6.8), (1, 1, 6.4)))
# the bow behind the hand, by how far it has come
FAN = (((1, -1, 9.6), (2, -2, 9), (1, -2, 9), (3, -2, 8.6), (0, -2, 9)),
       ((1, -1, 9.6), (1, -2, 9.6), (2, -2, 9.6), (2, -3, 9.4), (3, -3, 9.6), (4, -3, 9.2), (5, -2, 8.6), (3, -1, 8)),
       ((1, -1, 9.6), (1, -2, 9.6), (2, -2, 9.6), (2, -3, 9.6), (3, -3, 9.6), (4, -4, 9.6), (3, -4, 9), (5, -4, 9.4), (6, -4, 9), (6, -3, 9.4), (4, -2, 8), (5, 0, 8)),
       ((1, -1, 9.6), (1, -2, 9.6), (2, -2, 9.6), (2, -3, 9.6), (3, -3, 9.6), (4, -3, 9.6), (4, -4, 9), (5, -4, 9.4), (6, -3, 9.6), (3, -1, 8), (6, -1, 8.6), (6, 2, 8)))


def spray(T, hand, f, far):
    """The water that breaks on the hand and goes on past the finger tips, in a bow of drops that grows for three poses."""
    for x, y, s in FAN[far]:
        T.dot(hand[0] + f * x, hand[1] + y, 'nc_innerfall', max(s, 9.6))


def scene(p, art):
    p = (p + START) % BEATS
    im, d = gorge(p, art), density(p, art)
    curtain(im, d, p, art)
    T, u = Tones(), UP[art]
    roof(T, art)
    path(T, art, density(START, art))
    who, _ = at_pose(HITS, p)
    P = Tones()
    ARMS.clear()
    a = walker(P, 'he', at_pose(HE_X, p), FOOT - u, at_pose(HE_LEGS, p), at_pose(HE_ARM, p), at_pose(HE_FACE, p), 1, at_pose(HE_LOOKS, p))
    b = walker(P, 'she', at_pose(SHE_X, p), FOOT - u, at_pose(SHE_LEGS, p), at_pose(SHE_ARM, p), at_pose(SHE_FACE, p), at_pose(SHE_LOOKS, p), at_pose(SHE_LOOKS, p), at_pose(SHE_BOWS, p))
    rope(T, p, art, a if who > 0 else b)
    rail(T, art)
    shadow(T, at_pose(HE_X, p), art)
    shadow(T, at_pose(SHE_X, p), art)
    for x, y, k in DROPS.get(p, ()):
        P.dot(x, y - u, 'nc_innerfall', max(k, 9.6))
    for i, n in enumerate(P.names):
        T.put((P.step >= 0) & (P.name == i), n, P.step)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'behind the falls')


if __name__ == '__main__':
    walls = {'the rock overhead': [(y, pk.shade('nc_hollowrock', s)) for y, s in WALL[:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
