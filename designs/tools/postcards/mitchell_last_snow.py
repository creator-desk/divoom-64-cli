"""mitchell-last-snow: early April at the top of Mount Mitchell, where a junco shakes the last snow off a twig and a green bud comes to light, while a hiker looks down from the round platform at ridge below ridge turning green; in the North Carolina series, for 4 April 2029, on a 64x64 LED panel.

The picture. Winter above, spring below. At the left stands a ragged Fraser fir, half bare on the side the wind comes from, old snow on the boughs of the other. At the right is the observation platform, a low round drum of rough stone with a concrete rim, a slim rail that runs unbroken round its edge and a ramp that climbs along its front. A hiker in a teal woolly hat and a rust jacket stands inside the rail, both hands on it where it rounds the end, and looks down. The horizon is at the height of her chin: everything else lies under her, ten ridges one below the other, cold blue, slate, blue green and at last fresh green, with blue air in each valley and most of it in the lowest, right behind the edge of the summit. Between fir and platform the bare stem of an elder rises from dead grass and old snow, a thinner stem beside it from the same foot, ice on its shoots, a cap of snow on its tip.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A junco has landed on the elder. The stem dips lower and lower under it, until the snow slides off the tip in one soft lump. The stem springs up, throws the bird into the air, and there at the tip is a green bud that had been under the snow all the time. The lump lands with a small thump. The junco sits down again, very upright. The hiker, who was looking for spring miles away and far below, turns her head at the thump, looks down at the bird and sees it, and the corner of her mouth goes up. The junco flies back behind the fir, and she lifts her head to look out over it all, before she bends over the valley again.

How the loop closes. The wind takes fine snow off the boughs of the fir and lays it on the tip of the stem, first a dusting, then a cap; the stem bends a little and the bud is hidden. The junco comes back from behind the fir, the way it went. The fallen lump has become part of the old snow on the ground. All the while the shadow of one cloud slides over the ridges, and it is out of the picture when the loop starts again.

The face. Clock and date stand on the deep cold sky with the light text pair; nothing moves above row 28. Hiker, platform, junco and ridges are all below it, the fir stands at the left edge clear of the digits. The art version is the same drawing eleven rows higher, with more of the slopes, the wall and the ground.

Facts, each from a page that was read. Wikipedia on Mount Mitchell: 6,684 feet high, the highest mountain of the United States east of the Mississippi; a mean April snowfall of 7.1 inches, on 2.5 days; a mean April low of 32 degrees Fahrenheit; spruce and fir on the summit, most of the old Fraser firs killed by an insect in the last century; a new observation deck opened in January 2009. The Center for Land Use Interpretation: the platform stands a mere ten feet or so above the ground. Wikipedia on the Fraser fir: usually 10 to 15 m high, boughs level or rising by up to 40 degrees, the crown open with age, up to the summit of Mount Mitchell itself. Wikipedia on the dark-eyed junco: grey head and breast, white belly, pale pinkish bill, white outer tail feathers; the Carolina form lives in the Appalachians all year. The plant pages of NC State Extension: the red elder grows in spruce and fir forests at high elevations. The Forest Service's research pages: spring comes later at a fixed rate with height, because of temperature. Known only as a search engine quotes them: the Carolina Bird Club has the junco in the Black Mountains all year; summit reports call the deck a circular one of stone and mention ice along the walls of its ramp; a city guide says that snow and ice can linger at the summit well into April; a Minnesota season watch has the buds of the red elder swelling in the first half of that month.

Sizes, at 11 px to the metre. The hiker is 19 px and a bobble, 1.7 m. The deck stands 17 to 21 px above the ground on the art version and 10 to 13 on the face, 1 to 2 m where life has 3; the drum is 62 px wide, half of it in the picture, 5.6 m where our own estimate is 11. The rail is 7 px, some 0.65 m and little more than half its true height: at her hip, so that face and forearms stay clear of it. The left fir is 57 px, some 5 m, a young one.

Where it departs from them. The elder and the junco stand close to the viewer and are drawn about five times larger than the hiker's scale: 8 px long sitting for 0.15 m. The ramp is far steeper than a wheelchair could use. In the first week of April the green has not climbed as far up as here; the plan's line asks for it. The platform, the hiker and the trees are ours and copy no real person and no photograph.

Set here for the series: `RIDGES` with `land` for ridge below ridge with blue air in the valleys, `fir`, `stones` for a wall of rough stone, `drum` with `rim`, `twig` and `stem` for a stem that bends and springs.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mitchell-last-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Two Seasons", "category": "nature",
        "description": "Early April on Mount Mitchell in North Carolina, the highest mountain east of the Mississippi. Up here snow and ice still hold on among the dark firs, while far below ridge after ridge is turning green. A junco lands on an icy twig, the snow slides off with a small thump, and the hiker on the round platform looks round: a green bud. Spring has climbed all the way up. "
                       "#northcarolina #mountains #junco #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'nc_helmetlime': pk.make_ramp(['#1E4026', '#3C7A2A', '#72B032', '#ACD850', '#DCF29A', '#FAFFE2']),
    'nc_ridgeshade': pk.make_ramp(['#10223C', '#20405E', '#3E667E', '#7898A4', '#B8CAC6', '#EEF0E2']),
    'nc_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'nc_viaduct': pk.make_ramp(['#3E4656', '#6A7078', '#9A9C9A', '#C6C4B8', '#E8E4D4', '#FEFCF2']),
    'nc_summitblue': pk.make_ramp(['#0E2A62', '#1A4C92', '#407CBA', '#86B2D6', '#C6DCE8', '#F8FAF6']),
    'nc_springice': pk.make_ramp(['#4A5E8E', '#7C94B8', '#B0C6D8', '#D6E4EA', '#F0F6F4', '#FFFFFC']),
    'nc_summitfir': pk.make_ramp(['#0C1A22', '#183230', '#2E5044', '#587664', '#98AC98', '#E2E8DA']),
    'nc_skinhoney': pk.make_ramp(['#38202A', '#7A4A38', '#BA7E50', '#E4B07A', '#FAD6A8', '#FFF2DA']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_thawbrown': pk.make_ramp(['#1C1A26', '#40342E', '#6E5840', '#A08A66', '#CCC4AA', '#F4F6EE']),
    'nc_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nc_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nc_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'nc_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nc_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nc_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'nc_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
})
# drawn in quarter steps
FINE = ('nc_ridgeshade', 'nc_summitblue', 'nc_slate',)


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


def curve(x, pts):
    """A line through the points, read at the columns x."""
    return np.interp(x, *zip(*pts))


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. Everything is one drawing; the art version stands UP rows higher and shows the slope below
UP = {True: 11, False: 0}
START = 5                                                                     # the pose of the story that opens the loop

# ---- the ridges, far to near: the crest as points, the ramp, the step at the crest, how much paler each row below it is, how much blue air lies before it
RIDGES = (
    (((0, 36), (9, 35), (17, 36), (27, 34), (36, 35), (48, 34), (63, 35)), 'nc_summitblue', 5.5, .16, 0),
    (((0, 38), (8, 37), (15, 38), (24, 36), (31, 38), (42, 36), (52, 37), (63, 36)), 'nc_summitblue', 4.5, .3, 0),
    (((0, 39), (10, 40), (19, 41), (28, 38), (37, 40), (48, 38), (63, 40)), 'nc_summitblue', 3.4, .4, 0),
    (((0, 40), (8, 41), (15, 43), (23, 43), (31, 41), (36, 41), (38, 44), (63, 44)), 'nc_ridgeshade', 3.0, .5, 0),
    (((0, 47), (10, 46), (18, 45), (25, 45), (33, 43), (42, 42), (63, 43)), 'nc_livewoods', 2.2, .6, .36),
    (((0, 46), (8, 46), (15, 47), (22, 49), (30, 50), (37, 49), (63, 50)), 'nc_newleaf', .3, .55, .32),
    (((0, 56), (10, 54), (18, 53), (25, 51), (31, 50), (37, 52), (63, 53)), 'nc_newleaf', .9, .6, .16),
    (((0, 53), (8, 54), (16, 57), (24, 58), (31, 57), (38, 56), (63, 56)), 'nc_newleaf', 1.2, .5, .16),
    (((0, 58), (10, 59), (18, 61), (27, 64), (37, 66), (63, 67)), 'nc_newleaf', .7, .5, .3),
    (((0, 72), (12, 69), (20, 67), (29, 65), (37, 63), (63, 63)), 'nc_livewoods', 2.5, .4, .42),
)
SKY = {False: ((0, 0), (12, .4), (25, 1.0), (28, 1.9), (32, 4.2), (36, 6.6)), True: ((0, .6), (10, 1.7), (18, 3.6), (25, 6.6))}


def land(im, p, art):
    """The sky, and ridge below ridge from cold blue to spring green, blue air in each valley, the shadow of a cloud sliding over them."""
    u = UP[art]
    y = YY + u
    im[:] = colours('nc_summitblue', whole(np.interp(YY, *zip(*SKY[art])), 4))
    air = colours('nc_summitblue', np.full((N, N), 6.0))
    for k, (pts, name, s, fall, far) in enumerate(RIDGES):
        top = np.round(curve(XX, pts) + 1.3 * (vn(XX / 3.1, 0 * XX, 1.0, k + 1) - .5))
        on = y >= top
        down = np.minimum(y - top, 5)
        spur = vn((XX + (.9 if k % 2 else -.9) * y) / 5.5, y / 9.0, 1.0, 21 + k)         # spurs that run down the flank
        t = s + fall * down - .5 * ((y == top) & (k > 3)) + (.35 * (spur > .62) - .35 * (spur < .34)) * (k > 1)
        shade = ((XX - cloud(p)) / 12) ** 2 + ((y - 52) / 6) ** 2 + .5 * (vn(XX / 5, y / 3, 1.0, 9) - .5) < 1
        c = colours(name, whole(t - .6 * (shade & (k > 3)), 4))
        w = np.round((far + .05 * down * (k > 3)) * 10)[..., None] / 10
        im[on] = (c + (air - c) * w)[on]


def cloud(p):
    """The middle column of the cloud's shadow; it is out of the picture when the loop closes."""
    return -20 + 104 * p / BEATS


# ---- the firs: narrow, ragged, half bare on the windward side
def fir(T, x, top, foot, half, seed, snow):
    """A Fraser fir, its trunk at column x from row top to row foot: boughs of unlike length that tilt upward, few on the windward side, old snow on some of those in the lee, on the right."""
    span = foot - top
    T.put((XX == round(x)) & (YY >= top) & (YY <= foot), 'nc_summitfir', 1.4)
    T.put((XX == round(x) + 1) & (YY >= top + 9) & (YY <= foot), 'nc_summitfir', .8)
    for side in (-1, 1):
        y, k = top + 1 + (side > 0), 0
        while y < foot - 1:
            k += 1
            a, b, c = (float(_hash(k, seed + 7 * side, i)) for i in (3, 8, 5))
            n = half * min(1, .14 + (y - top) / span * 1.3) * (.4 + .75 * a)
            if side < 0 and b > .6:
                n *= .35
            n = int(round(n))
            thick = 2 + (n > 5) + (c > .6)
            for i in range(n + 1):
                r = y - int(round(i * i * .04))
                for j in range(thick if i < n * .5 else 2 if i < n else 1):
                    T.dot(x + side * i, r + j, 'nc_summitfir', 2.8 - .7 * j + .4 * (side > 0))
            if side > 0 and n > 2 and c < snow:
                i0 = int(b * n * .4) + 1
                for i in range(i0, n + (b > .5)):
                    T.dot(x + i, y - int(round(i * i * .04)), 'nc_springice', 7.4 if i < n else 5.6)
                    if i0 < i < n - 1 and n > 4:
                        T.dot(x + i, y - int(round(i * i * .04)) - 1, 'nc_springice', 8.0)
            y += 2 + (n > 3) + (c > .5)


# ---- the platform: a low round drum
MID, WIDE, DEEP = 68, 31, 4.6                                                  # its middle column, half its width, half its depth as the eye sees it
DECK = 46                                                                     # the row of the deck at its left end
RAIL = 7                                                                      # hip height on her
FOOT = {True: 67, False: 60}                                                    # the row on which the drum stands


def rim(x):
    """Rows by which the near edge lies below the left end at column x."""
    return DEEP * np.sqrt(np.clip(1 - ((x - MID) / WIDE) ** 2, 0, 1))


def stones(a, b, seed):
    """Rough stones fitted together: how light each one is, and where the joints run. a, b: columns and rows on the wall, in stones."""
    i, j = np.floor(a), np.floor(b)
    d = []
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            q, r = i + di, j + dj
            d.append(((q + .15 + .7 * _hash(q, r, seed) - a) ** 2 + (r + .2 + .6 * _hash(q, r, seed + 1) - b) ** 2, _hash(q, r, seed + 2)))
    dist, tone = np.stack([v for v, _ in d]), np.stack([v for _, v in d])
    o = np.argsort(dist, 0)
    near, second = np.take_along_axis(dist, o[:1], 0)[0], np.take_along_axis(dist, o[1:2], 0)[0]
    return np.take_along_axis(tone, o[:1], 0)[0], np.sqrt(second) - np.sqrt(near)


def drum(T, art):
    """The drum: pale deck, a coping of concrete that follows the curve, rough stone below it, shaded toward the right."""
    y = YY + UP[art]
    on = np.abs(XX - MID) <= WIDE
    near, far = np.round(DECK + rim(XX)), np.round(DECK - rim(XX))
    T.put(on & (y >= far) & (y <= near), 'nc_viaduct', whole(6.0 - .8 * (y < DECK), 2))
    T.put(on & (y > near) & (y <= near + 2), 'nc_viaduct', whole(7.6 - 2.6 * (y > near + 1), 2))
    turn = np.degrees(np.arcsin(np.clip((XX - MID) / WIDE, -1, 1)))              # how far round the drum a column is
    light = 5.6 - 2.6 * np.clip((turn + 60) / 60, 0, 1) - 1.0 * (turn < -74)
    down = y - near - 3
    tone, gap = stones(turn / 9.5, down / 3.4, 5)
    T.put(on & (down >= 0) & (y <= FOOT[art]), 'nc_hardstone', whole(light + 1.6 * (tone - .5) - 1.1 * (gap < .16) - .8 * (down == 0), 2))


def posts(T, art, back):
    """The rail: one bar that runs unbroken round the deck, and slim posts below it that stand closer together where the edge turns away. The far half is drawn before the hiker and the near half after her, so that she stands inside it."""
    u, side = UP[art], -1 if back else 1
    turn = np.radians(np.arange(0, 90, .5))
    for x, r in zip(MID - WIDE * np.cos(turn), DEEP * np.sin(turn)):
        T.dot(x, round(DECK + side * r - RAIL) - u, 'nc_steel', 3.0)
    for a in (46, 70) if back else (8, 31, 57, 82):
        x, foot = MID - WIDE * np.cos(np.radians(a)), DECK + side * DEEP * np.sin(np.radians(a))
        for j in range(1, RAIL):
            T.dot(x, round(foot) - j - u, 'nc_steel', 3.0)


def ramp(T, art):
    """The ramp: it sets out from the ground at the front of the drum and climbs to the right along it, a pale way on a low wall of stone."""
    y = YY + UP[art]
    way = np.round(curve(XX, ((44, FOOT[art] - 1), (66, FOOT[art] - (8 if art else 6)))))
    on = XX >= 44
    T.put(on & (y >= way - 1) & (y < way), 'nc_viaduct', 5.0)
    T.put(on & (y == way), 'nc_viaduct', 8.0)
    tone, gap = stones(XX / 4.2, (y - way) / 3.2, 17)
    T.put(on & (y > way) & (y <= FOOT[art]), 'nc_hardstone', whole(5.0 + 1.4 * (tone - .5) - .9 * (gap < .16) - 1.4 * (y == way + 1), 2))


GROUND = {False: ((0, 56), (6, 57), (12, 59), (18, 61), (24, 62), (30, 61), (37, 60), (63, 60)), True: ((0, 66), (6, 65), (13, 67), (20, 70), (26, 70), (32, 68), (38, 67), (63, 67))}
OLD = {False: ((6, 60, 7, 2.2), (28, 63, 8, 1.6), (47, 62, 9, 1.4)), True: ((5, 67, 8, 2.4), (24, 73, 9, 1.8), (47, 68.6, 10, 1.6), (58, 73, 8, 1.4), (4, 73, 7, 1.4))}


def ground(T, art):
    """The top of the mountain: dead brown grass, old snow where the fir and the drum shade it. It dips in the middle, and there one looks down."""
    y = YY + UP[art]
    top = np.round(curve(XX, GROUND[art]) + 1.2 * (vn(XX / 2.3, 0 * XX, 1.0, 61) - .5))
    on = y >= top
    T.put(on, 'nc_thawbrown', whole(4.0 + .8 * (vn(XX / 1.3, y / 2.2, 1.0, 62) > .6) - 1.0 * (vn(XX / 2.4, y / 1.6, 1.0, 63) < .3) + .6 * (y == top), 2))
    for x0, y0, a, b in OLD[art]:
        v = ((XX - x0) / a) ** 2 + ((y - y0) / b) ** 2 + 1.0 * (vn(XX / 2.6, y / 1.4, 1.0, 64) - .5)
        T.put(on & (v < 1), 'nc_springice', whole(6.4 - 1.8 * (v > .7) + 1.0 * (y < y0 - b * .4), 2))


# ---- limbs: two bones of one length each, the joint found from both ends
ARM = 3.3
ARMS = []


def joint(a, c, bone, side):
    """The joint between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


# ---- the hiker, facing left; AT is the column of her heels' middle. t T wool, c cuff, h hair, s skin, e eye, m mouth, n nose
AT = 47
HAT = ['...cc...', '..tttT..', '.cccCcC.']
HEADS = {
    'far': ['.ssshhh.', '.ssshhh.', '.seshhh.', 'nssshhh.', '.mmshhh.'],
    'turn': ['hssssshh', 'hssssshh', 'hseseshh', 'hosmsshh', 'hmmssshh'],
    'out': ['.ssshhh.', '.seshhh.', 'nssshhh.', '.mmshhh.', '.ssshhh.'],
}
BODY = ['.jjjj.', 'jjjjjv', 'jjjjjv', 'jjjjjv', 'jjjjjv', '.jjjv.', '.ggGGG', '.gg.GG', '.gg.GG', '.gg.GG', '.kk.KK', 'kkkKKK']
DOES = {0: 'far', 12: 'turn', 21: 'out', 27: 'far'}
LEAN = 1                                                                      # she leans on the rail: columns by which her shoulders are ahead of her hips


def colour():
    return dict(t=('nc_cloth_teal', 4.4), T=('nc_cloth_teal', 5.2), c=('nc_cloth_teal', 6.4), C=('nc_cloth_teal', 5.6), h=('nc_hair', 1.0), s=('nc_skinhoney', 6.0), n=('nc_skinhoney', 6.0), e=('nc_hair', 0), o=('nc_skinhoney', 6.8), m=('nc_skinhoney', 5.0),
                j=('nc_cloth_rust', 4.2), v=('nc_cloth_rust', 3.2), g=('nc_thawbrown', 4.0), G=('nc_thawbrown', 5.2), k=('nc_bark', 3.0), K=('nc_bark', 2.0))


def arm(T, a, c, far):
    b = joint(a, c, ARM, -1)
    ARMS.append((a, b, c, far))
    s = 3.6 if far else 5.8
    for q in stroke(a, b) + stroke(b, c):
        T.dot(q[0], q[1] + 1, 'nc_cloth_rust', s - 1.4)
    for q in stroke(a, b) + stroke(b, c):
        T.dot(*q, 'nc_cloth_rust', s)


def hand(T, c, far):
    x, y = (int(np.floor(v + .5)) for v in c)
    for i, j in ((0, 0), (-1, 0), (0, 1), (-1, 1)):
        T.dot(x + i, y + j, 'nc_skinhoney', 5.2 if far else 6.0)


def hiker(T, art, head):
    """She stands at the left end of the platform behind the rail and leans on it with both hands."""
    C, y0 = colour(), DECK - UP[art]
    top = y0 - 11
    for j, row in enumerate(BODY):
        T.sprite([row], AT - 3 - int(round(LEAN * max(0, 5 - j) / 5)), top + j, C)
    T.sprite(HAT + HEADS[head], AT - 4 - LEAN, top - 1, C)


def hands_on(T, art):
    """Both hands on the rail in front of her, the arms from the shoulders with their elbows hanging."""
    y0 = DECK - UP[art]
    top, bar = y0 - 11, y0 - RAIL
    for x, y, a, far in ((MID - WIDE + 1, bar - 1, 2.4, True), (MID - WIDE + 3.4, bar + 1, 1.0, False)):
        arm(T, (AT - LEAN - a, top + 1.0), (x, y), far)
        hand(T, (x, y), far)


# ---- the twig: an elder's bare stem with one bud at its tip, bent by what lies on it. LOW: rows by which the twig stands higher on the art version
LOW = {True: 5, False: 0}
ROOT, TIP = (14, 62), (26, 50)
SAG = {0: 1.0, 5: 2.0, 6: 3.0, 7: 4.0, 8: -2.0, 9: .8, 10: -.6, 11: 0, 20: -.8, 21: .4, 22: 0, 27: .5, 29: 1.0}
LOAD = {0: 3, 8: 0, 25: 1, 27: 2, 29: 3}
SNOW = (((-1, -1, 7), (0, -1, 7.6), (1, -1, 7)),
        ((-2, -1, 7), (-1, -1, 7.6), (0, -1, 8), (1, -1, 8), (2, -1, 7), (0, -2, 8), (1, 0, 6), (2, 0, 5)),
        ((-2, -1, 7), (-1, -1, 7.6), (0, -1, 8), (1, -1, 8), (2, -1, 7.6), (3, -1, 6), (-1, -2, 7.6), (0, -2, 8), (1, -2, 8), (2, -2, 7), (1, 0, 6), (2, 0, 6), (3, 0, 5), (2, 1, 5)))


def stem(p):
    """The points of the twig from root to tip at pose p."""
    s = at_pose(SAG, p)
    t = np.arange(25) / 24
    return list(zip(ROOT[0] + (TIP[0] - ROOT[0]) * t ** .85, ROOT[1] + (TIP[1] - ROOT[1]) * (1 - (1 - t) ** 2.2) + s * t ** 2))


def pixel(q):
    return tuple(int(np.floor(v + .5)) for v in q)


def twig(T, p, art):
    """The bare stem with its side shoots and a thinner one from the same foot, ice along its upper side, and at the tip the bud, or the snow that hides it. Returns its row at each column."""
    u = LOW[art]
    way = [pixel(q) for q in stem(p)]
    for j in range(1, 9 if art else 2):
        T.dot(ROOT[0] - (j > 4), ROOT[1] + j - u, 'nc_bark', 2.0)
    for a, b, s in ((ROOT, (13, 57), 3.0), ((13, 57), (11, 52), 3.0), ((12, 55), (13, 53), 3.4), (way[5], (18, 51), 2.6)):
        for q in stroke(a, b):
            T.dot(q[0], q[1] - u, 'nc_bark', s)
    for x, y in way:
        T.dot(x, y - u, 'nc_bark', 2.0)
    for x, y in ((way[11][0], way[11][1] - 1), (way[12][0], way[12][1] - 1), (11, 51), (18, 50)):
        T.dot(x, y - u, 'nc_springice', 6.0)
    x, y = way[-1][0], way[-1][1] - u
    n = at_pose(LOAD, p)
    if n < 3:
        for i, j, s in ((1, 0, 4.0), (1, -1, 7.4), (2, -1, 6.4), (0, -2, 7.0), (2, -2, 7.8), (3, -1, 7.4), (3, -2, 8.0)):
            T.dot(x + i, y + j, 'nc_helmetlime', s)
    for i, j, s in SNOW[n - 1] if n else ():
        T.dot(x + i, y + j, 'nc_springice', s)
    return dict(sorted((i, j - u) for i, j in way))


LUMP = {8: 55, 9: 59}


def lump(T, p, art):
    """The snow that slid off: one soft lump, then a low burst where it lands on the old snow."""
    x, floor = TIP[0] + 2, 61
    if p in LUMP:
        y = LUMP[p] - LOW[art]
        T.sprite(['.ww.', 'wwww', 'wwwv', '.vv.'], x - 2, y + 1, dict(w=('nc_springice', 8), v=('nc_springice', 5.6)))
    elif 10 <= p < 13:
        rows = {10: ['..w....', 'w....w.', '..www..', '.wwwwww'], 11: ['.......', 'w.....w', '..www..', '.wwwww.'], 12: ['..www..']}[p]
        T.sprite(rows, x - 3, floor, dict(w=('nc_springice', 7.6)))


# ---- the junco, facing right. g slate, G darker slate, w white, e eye, b bill, l legs
JUNCO = {
    'perch': ['...ggg..', '..ggegb.', '..gggg..', '.GGgggg.', 'GGGgwww.', 'GGwwwww.', 'wt.l..l.'],
    'tall': ['....gg..', '...gggg.', '...ggegb', '...gggg.', '..ggggg.', '.GGgggg.', '.GGwwww.', 'GG.www..', 'wt.l.l..'],
    'lift': ['GG.......', '.GGGG....', '..GGGGgg.', '...GGgegb', '.GGggggg.', 'wGgwwww..', 'w.l..l...'],
    'up': ['GGG.......', '.GGGGG....', '..GGGGGgg.', 'GGgGGGgegb', 'wwggwwwg..'],
    'fold': ['......gg.', '.GGGGgegb', 'GGGGgggg.', 'wwggwwww..'],
    'down': ['.......gg.', 'GGgggggegb', 'wwgGGGggg.', '..GGGwww..', 'GGGG......'],
}
FLY = {1: (2, 51, 'up'), 2: (8, 47, 'down'), 3: (14, 42, 'up'), 4: (20, 43, 'up')}
SITS = {5: 'perch', 8: 'lift', 10: 'tall', 13: 'perch', 17: 'tall', 19: 'perch'}
AWAY = {20: (15, 43, 'up'), 21: (9, 42, 'down'), 22: (3, 45, 'fold')}


SEAT = 23                                                                     # the column where it sits


def junco(T, p, art, at):
    """The junco flies in from behind the fir, sits, is thrown up a little by the twig, sits again, and goes back the way it came."""
    C = dict(g=('nc_slate', 3.0), G=('nc_slate', 2.0), w=('nc_whitestone', 9), t=('nc_slate', 1.4), e=('nc_hair', 0), b=('nc_skinrose', 7), l=('nc_bark', 5))
    if p in FLY or p in AWAY:
        x, y, how = {**FLY, **AWAY}[p]
        T.sprite(JUNCO[how], x - 4, y + 2 - LOW[art], C, flip=p in AWAY)
    elif 5 <= p < 20:
        T.sprite(JUNCO[at_pose(SITS, p)], SEAT - 4, at[SEAT] - 1 - {8: 1, 9: 3}.get(p, 0), C)


def drift(T, p, art):
    """Fine snow that the wind takes off the fir's boughs and lays on the twig."""
    if 22 <= p < 31:
        for k in range(15):
            a, b, c = (float(_hash(k, 2, i)) for i in (4, 5, 6))
            t = (p - 21.6 - .36 * k) / 4
            if 0 < t < 1:
                x, y = 12 + 13 * t + 1.5 * (a - .5), 40 + 7.5 * t ** 1.3 + 7 * (b - .5) * (1.15 - t)
                T.dot(x, y - LOW[art], 'nc_springice', 7.0)
                if c > .5:
                    T.dot(x + 1, y - LOW[art], 'nc_springice', 5.6)


def scene(p, art):
    p = (p + START) % BEATS
    im = np.zeros((N, N, 3))
    land(im, p, art)
    T = Tones()
    u = UP[art]
    fir(T, 61, 24 - u, 48 - u, 6, 3, .3)
    fir(T, 54, 31 - u, 47 - u, 3.6, 5, .3)
    ground(T, art)
    drum(T, art)
    posts(T, art, True)
    hiker(T, art, at_pose(DOES, p))
    posts(T, art, False)
    ramp(T, art)
    hands_on(T, art)
    fir(T, 3, 1 if art else 7, 58 if art else 61, 9, 11, .46)
    lump(T, p, art)
    at = twig(T, p, art)
    junco(T, p, art, at)
    drift(T, p, art)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'two seasons')


if __name__ == '__main__':
    walls = {'the cold sky': [(y, pk.shade('nc_summitblue', s)) for y, s in SKY[False][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
