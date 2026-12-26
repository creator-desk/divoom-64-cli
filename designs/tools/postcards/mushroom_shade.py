"""mushroom-shade: one of the Kansas series, held for 17 June 2029.

The picture. Noon at Mushroom Rock in Kansas: a broad, broken roof of brown sandstone reaches in from the right on a waisted stalk of paler beds, over dry pale ground and a green rise at the horizon. The only shade far and wide is one cool blue pool round the foot of the stalk. In it sit a cyclist in an orange shirt with a red-brown ponytail, a woman in a white dress, a tall dark-skinned man with short black hair and a small boy, all four facing the same way, evenly spaced and each wholly apart from the next. Behind them, at the back edge of the shade, sits a black and white dog. A bicycle leans on a stone in the sun.

The story (48 frames of 200 ms, 32 poses, beats of three frames). The shade creeps to the right, evenly, six columns in the row of the feet, one more than the cyclist moves; like a clock's hand it turns round the stalk, so its far end at the back goes faster. Frames 4-10: the dog is the first to lose it, squints, gets up and runs off behind the stalk. Frames 9-31: the others make room from the far end, one after the other: the boy, the man, the woman and last the cyclist, whose back the sun reaches first: she looks at it over her shoulder, turns back and nods to the woman. Nobody gets up: they scoot by their legs alone, the hands in front of them on the knees: the heels come close and the body leans forward, the body slides up to the heels with a little dust, the legs go out again, and they end up closer together. Frames 16-33: the dog comes out on the other side of the stalk, sits down at the end of the row, where the shade has just arrived, and pants: the best place of all. Frames 33-46: a small cloud takes the sun and the sand grows a little darker; as it does not matter now where anybody sits, they scoot back, the dog runs back too, and the shade goes back softly with them. When the sun is out again everything is where the loop began.

Everybody is already sitting there when the loop begins; the arriving, one by one, would have left no time for the shade to move. The pool goes back under the cloud, which no real shade does.

The face has the clock and the date on the shaded side of the cap, which fills the upper half; the art stands farther back, with the cap's upper edge in the sun and more sky. Nothing changes above row 28 in the face; there the cloud passes through the strip of sky under the cap, and the stalk is broader where it carries the cap.

What the pages say. GeoKansas (University of Kansas, Mushroom Rock State Park): the rocks are sandstone of the Dakota Formation, sand laid down along a shoreline about 100 million years ago; circulating water left a limy cement between the grains in places, and those harder concretions stayed when the softer sandstone round them wore away. The Kansas Geological Survey (The Geologic Record, 1997): the cap is such a concretion, the stem is softer sandstone and wears faster. GeoKansas (Smoky Hills, rocks and minerals): concretions there and at Rock City are up to 27 feet across, 8.2 m. The Kansas Sampler Foundation: a state park of five acres, dedicated in 1965, looked after from Kanopolis State Park. No page that was opened gives the height of the rock.

Sizes on the panel. The people are 11 to 14 px high as they sit, the women with their knees up, the man and the boy with their legs stretched out, the bicycle 15 px long, the dog 10 px long sitting and 12 in a stretched run. The rock stands farther back and is drawn smaller than life beside them: the cap shows 62 px in the art and runs on past the edge. The shape is not copied from a photograph. The shade is wider than a noon sun in June would leave it, so that four people fit in it.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mushroom-shade'
FRAMES, SPEED = 48, 200
META = {"title": "Room Underneath", "category": "cartoon",
        "description": "Noon at Mushroom Rock in Kansas: a great sandstone cap on a thin stalk, and one round pool of shade below it. A cyclist and a family sit in it, and as it creeps on they all shuffle after it, one by one. The dog walks round the other way and gets the best place. "
                       "#kansas #sandstone #shade #june #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_roundstone': pk.make_ramp(['#3C2028', '#744038', '#A86850', '#CC9068', '#E8C090', '#FCECCC']),
    'ks_cloudhill': pk.make_ramp(['#16404A', '#2A6458', '#4E8C56', '#8CB85C', '#C6DC80', '#F4F8C8']),
    'ks_shadedust': pk.make_ramp(['#383C60', '#5E6086', '#908EA6', '#CABEAA', '#F0E2C2', '#FFFDF0']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ks_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('ks_cloudhill', 'ks_shadedust',)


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

    def over(self, below):
        """Lay it over another painting of the same kind."""
        for i, name in enumerate(self.names):
            below.put((self.name == i) & (self.step >= 0), name, self.step)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


ROCK, GROUND, SKY, GRASS = 'ks_roundstone', 'ks_shadedust', 'ks_bigsky', 'ks_shortgrass'
FAR = 38

# ---- the rock. Edges as (column, row) corners, joined without smoothing, so that every bed breaks off square
UNDER = {False: ((0, 28), (5, 28), (6, 30), (14, 30), (15, 29), (29, 29), (30, 28), (52, 28), (53, 28), (60, 27), (63, 27)),
         True: ((0, 21), (3, 21), (4, 24), (12, 24), (13, 23), (21, 23), (22, 21), (33, 21), (34, 22), (54, 22), (55, 20), (59, 20), (60, 19), (63, 19))}
OVER = {False: None,
        True: ((0, 8), (8, 8), (9, 6), (18, 6), (19, 7), (24, 7), (25, 4), (39, 4), (40, 5), (47, 5), (48, 2), (58, 2), (59, 3), (63, 3))}
#      where the beds of the cap break off at its left end: (row, column)
END = {False: ((0, 6), (5, 6), (6, 4), (12, 4), (13, 5), (17, 5), (18, 1), (25, 1), (26, 3), (28, 3), (29, 7), (34, 7)),
       True: ((0, 6), (8, 6), (9, 3), (13, 3), (14, 4), (16, 4), (17, 2), (21, 2), (22, 4), (24, 4))}
#      the stalk, bed by bed: (first row, left column, right column, tone); each bed a step in or out, its two sides unlike
STALK = {True: ((15, 34, 58, 5.4), (24, 35, 58, 5.2), (27, 37, 57, 6.2), (31, 36, 55, 5.6), (33, 39, 55, 6.5), (36, 39, 53, 5.8), (39, 37, 54, 6.4), (41, 36, 56, 5.6), (43, 33, 57, 6.0)),
         False: ((26, 28, 61, 5.4), (30, 30, 60, 6.0), (32, 32, 58, 5.6), (34, 36, 57, 6.4), (36, 38, 55, 5.8), (39, 37, 54, 6.4), (41, 36, 56, 5.6), (43, 33, 57, 6.0))}


def steps(pts, at):
    """The value of a line of corners at `at`, in whole pixels."""
    x, y = zip(*pts)
    return np.round(np.interp(at, x, y))


JOINTS = {True: ((14, 9, 13), (15, 14, 16), (28, 14, 19), (43, 7, 12), (44, 13, 15), (53, 13, 18)), False: ()}


def cap(T, art):
    under = steps(UNDER[art], XX)
    over = steps(OVER[art], XX) if art else -9
    on = (YY <= under) & (YY >= over) & (XX >= steps(END[art], YY))
    d = under - YY
    slant = YY - .05 * XX * (1 if art else .4)
    bed = np.floor((slant + 1.2 * vn(XX, 0 * XX, 9, 4)) / 4.2)
    if art:
        s = 3.0 + .8 * (_hash(bed, 0 * bed, 8) - .5) * 2 - np.clip(5 - d, 0, 5) * .32
        top = YY - over
        s = np.where(top < 2, 7.6 - top, s)
    else:
        s = np.interp(YY, (0, 12, 24, 31), (1.0, 1.0, 1.1, 2.6)) + .3 * (_hash(bed, 0 * bed, 8) - .5)
        aside = (XX < 9) | (XX > 55) | (YY > 26)                         # beds and cracks are plain only where no digit stands
        s = s + np.where(aside, 1.0 * (_hash(bed, 0 * bed, 8) - .3), 0) + np.where(XX - steps(END[art], YY) < 2, 1.6, 0)
        for y, a, b in ((1, 12, 26), (2, 27, 33), (2, 44, 58), (27, 9, 24), (26, 25, 31), (27, 38, 50), (29, 14, 22), (28, 44, 60), (14, 57, 63), (20, 56, 61), (8, 58, 63)):
            s = np.where((YY == y) & (XX >= a) & (XX <= b), .5, s)
    s = s + (.5 if art else .3) * (vn(XX, YY * 2.5, 5, 3) - .5)
    T.put(on, ROCK, whole(s, 2 if art else 4))
    for x, y0, y1 in JOINTS[art]:                                        # upright joints, each inside one bed
        T.lift((XX == x) & (YY >= y0) & (YY <= y1) & on, -1.1 if art else -.5)
    return on


def stalk(T, art, p):
    under = steps(UNDER[art], XX)
    for i, (y0, a, b, tone) in enumerate(STALK[art]):
        y1 = STALK[art][i + 1][0] if i + 1 < len(STALK[art]) else 46
        on = (YY >= y0) & (YY < y1) & (XX >= a) & (XX <= b) & (YY > under)
        s = tone - np.where(XX > a + round((b - a) * (.5 + .1 * (i % 3 - 1)) - (edge(p) - 6) + .3 * (i % 3)), 1.4, 0) - np.where(XX > b - 2, .6, 0) - np.clip(3 - (YY - under), 0, 3) * .5
        s = s + .5 * (vn(XX, YY * 2, 4, 9) - .5) - np.where(YY == y1 - 1, .7, 0)
        T.put(on, ROCK, whole(s, 2))
    for x, y in ((45, 34), (45, 35), (46, 36), (46, 37), (46, 38), (41, 43), (42, 44)):
        if y > under[0, x]:
            T.step[y, x] -= 1.5


SHADE, DIM = 3.6, 1.5
TUFTS = ((1, 62, 1), (1, 47, 1), (15, 63, 1), (52, 63, 1))
#      what lies on the dry ground, the same in the sun and in the shade, and some of it across the edge: pebbles, two pixels each, and cracks, which wander
PEBBLES = ((3, 47), (27, 43), (60, 43), (24, 46), (3, 53), (16, 49), (45, 62), (61, 56), (33, 62), (6, 57), (55, 47), (11, 45), (3, 58), (22, 62), (60, 62))
CRACKS = (((11, 47), (12, 47), (13, 46), (14, 46), (14, 45), (15, 44), (16, 44)), ((53, 49), (54, 50), (55, 50), (56, 51), (57, 51), (57, 52), (58, 53), (59, 53)),
          ((55, 59), (56, 60), (57, 60), (58, 61), (59, 61)), ((36, 62), (37, 61), (38, 61), (39, 62), (40, 63)), ((3, 55), (4, 54), (4, 53)), ((17, 39), (18, 40), (19, 40)))


def edge(p):
    """The first column of the shade in the row of the feet: it creeps on evenly, six columns, and goes back softly while the cloud is over it."""
    return float(np.interp(p, (0, 20, 23, 29), (5.9, 11.8, 11.8, 5.9)))


#      the edge of the shade is as broken as the cap's: (first row, left end, right end, how many times as fast the left end goes), straight in between.
#      Like a clock's hand it turns round the stalk: the far end, at the back, goes three times as far as the near one
EDGES = ((40, 16, 38, 3), (43, 11, 45, 3), (46, 5, 49, 2), (49, 2, 52, 1), (53, 0, 50, 1), (61, 4, 44, 1), (62, 10, 31, 1), (63, 99, 0, 1))


def pool_left(x0):
    """The first shaded column in every row."""
    out = np.full((N, N), 99.)
    for y, a, _, far in EDGES:
        out[y:] = round(5.9 + far * (x0 - 5.9) + a)
    return out


def pool(p, x0):
    """The shade on the ground, the shape of the cap laid flat."""
    right = np.zeros((N, N))
    for y, _, b, _ in EDGES:
        right[y:] = round(x0 + b)
    return (XX >= pool_left(x0)) & (XX <= right) & (YY >= 40)


def cloud(p):
    """How far the shade of a small cloud lies over each column at pose p, 0 to 1: it comes and goes from the left, softly."""
    return np.clip((38 * (p - 20.6) - XX) / 60, 0, 1) - np.clip((38 * (p - 28.4) - XX) / 60, 0, 1)


#      a small cloud low over the land, on its way behind the rock
CLOUD = {True: ['....wwww......', '..wwwwwww.ww..', '.wwwwwwwwwwww.', 'zzwwzzwwwwzzzw'],
         False: ['..www....', '.wwwwwww.', 'zzwwzzwww']}


def land(T, art, p):
    if art:
        T.put(YY < FAR, SKY, whole(np.interp(YY, (0, 20, 37), (3.6, 5.4, 7.6)), 4))
        T.sprite(CLOUD[True], round(-14 + 1.6 * p), 32, dict(w=('ks_lastsnow', 8.6), z=('ks_lastsnow', 7.4)))
    else:
        T.put(YY < FAR, SKY, whole(np.interp(YY, (0, 20, 37), (2.6, 4.2, 6.6)), 4))
        T.sprite(CLOUD[False], round(-9 + 1.5 * p), 34, dict(w=('ks_lastsnow', 9), z=('ks_lastsnow', 7.4)))
    hill = 35.6 + .9 * np.sin(XX * .09 + .4) + .4 * np.sin(XX * .27)
    T.put((YY >= hill) & (YY < FAR), 'ks_cloudhill', 5.0)
    s = np.interp(YY, (FAR, 44, 63), (8.0, 7.6, 7.2)) + .5 * (vn(XX, YY * 2.4, 6, 12) - .5)
    T.put(YY >= FAR, GROUND, whole(s, 4))
    on = pool(p, edge(p))
    T.put(on, GROUND, SHADE)
    dim = cloud(p)
    T.put(YY >= FAR, GROUND, whole(np.where(on, SHADE + (5.5 - SHADE) * dim, s - DIM * dim), 4))
    T.lift((YY >= hill) & (YY < FAR), -.8 * dim)
    for x, y, k in TUFTS:
        for i, j in ((0, 0), (1, 0), (2, 0), (1, -1), (0, -1), (1, -2))[:6 if k else 3]:
            T.dot(x + i, y + j, GRASS, (6.4 if j else 5.2) - 2.6 * float(pool(p, edge(p))[min(y + j, 63), min(x + i, 63)]))
    for x, y in PEBBLES:
        for i, up in ((0, 1.0), (1, -.9)):
            T.dot(x + i, y, GROUND, T.step[y, x + i] + up)
    for way in CRACKS:
        for x, y in way:
            T.dot(x, y, GROUND, T.step[y, x] - .8)


# ---- who sits there, drawn facing right. h hair, i its shade, s skin, n nose, e eye, m mouth, o clothes, d their shade, t trousers, T their shade, l shin, k shoe
def who(skin, step, hair, tone, wear, st, legs, lt, bare, shoe):
    return dict(s=(skin, step), n=(skin, step - .2), e=('ks_hair', .4), m=(skin, step - .5), h=(hair, tone), i=(hair, tone + .9), o=(wear, st), d=(wear, st - 1.3), t=(legs, lt), T=(legs, lt - 1.1),
                l=(skin, step - .3) if bare else (legs, lt - .4), L=(skin, step - 1.3) if bare else (legs, lt - 1.4), k=shoe, K=(shoe[0], shoe[1] - 1.2), A=(wear, st - .9), a=(skin, step - .1), H=(skin, step + .3))


CYC = who('ks_skinlight', 4.3, 'ks_ginger', 2.6, 'ks_tangerine', 5, 'ks_denim', .8, True, ('ks_coral', 4.4))
MOM = who('ks_skinwheat', 5.6, 'ks_hair', .8, 'ks_cloth_white', 7.6, 'ks_cloth_white', 7.2, True, ('ks_boatblue', 4))
DAD = who('ks_skinchestnut', 4, 'ks_hair', .8, 'ks_paint_green', 5, 'ks_dog', 3, False, ('ks_hair', 1.6))
DAD.update(c=('ks_skinchestnut', 4.8), a=('ks_skinchestnut', 5), H=('ks_skinchestnut', 5.6))        # a lighter tone on cheek, forearm and hand
BOY = who('ks_skinwheat', 4.2, 'ks_hair', .8, 'ks_cloth_yellow', 6, 'ks_shirtblue', 3, True, ('ks_coral', 5))

#      three parts, which slide on one after the other: the top (head, neck, shirt), the seat with the thigh, and the lower legs from the knee down
HEADS = {'cyc': ['..hhhh...', '.hhhhhh..', 'hhhhsss..', 'hihsses..', 'h.sssssn.', 'h.ssssm..'],
         'mom': ['..hhhh....', '.hhhhhh...', '.hhhsss...', '.hhsses...', '.hhssssn..', '.hhsssm...'],
         'dad': ['..hhhh...', '.hhhhhh..', '.hhhsss..', '.hhsses..', '..ssccsn.', '..ssssm..'],
         'boy': ['.hhhh...', 'hhhhhh..', 'hhhsss..', '.hsses..', '.sssssn.']}
SHIRT = {'cyc': ['..oss....', '.odoo....', '.odooo...', '.oddoo...', '.ooo.....'],
         'mom': ['.hhsd.....', '.hdodo....', '.hdodd....', '..dddo....'],
         'dad': ['..oss....', '.odoo....', '.odooo...', '.oddoo...', '.ooo.....'],
         'boy': ['..sss...', '.oooo...', '.oooo...', '.oo.....']}
#      everybody sits flat on the ground, on four columns or more: at rest the two women have their knees up, the feet well in front of the seat; the man and the boy stretch their legs out, toes up.
#      The seat and the legs as one drawing, by how many columns the feet stand nearer to the seat (-) or farther from it (+) than at rest; the nearer, the higher the knee
LEGS = {'cyc': {0: ['.....ttt...', '.tttttll...', '.tttttll...', '.TTTT..kk..'],
                1: ['.....ttt...', '.ttttttll..', '.ttttt.ll..', '.TTTT...kk.'],
                2: ['.....ttt...', '.ttttttll..', '.ttttt..ll.', '.TTTT....kk'],
                -1: ['....ttt....', '.ttttll....', '.ttttll....', '.TTTT.kk...'],
                -2: ['....tt.....', '.tttll.....', '.tttll.....', '.TTTTkk....']},
        'mom': {0: ['..doodoo...', '..dooolL...', '.doooolL...', '.dddd..kK..'],
                1: ['..doodoo...', '..dooool...', '.doooo.lL..', '.dddd...kK.'],
                2: ['..doodoo...', '..dooooolL.', '.doooo..lL.', '.dddd....kK'],
                -1: ['..doodo....', '..doolL....', '.dooolL....', '.dddd.kK...'],
                -2: ['..dodo.....', '..dolL.....', '.doolL.....', '.ddddkK....']},
        'dad': {0: ['.ttt......', '.ttttt...k', '.tttttllkk', '.TTTTLLLkk'],
                -1: ['....ttt...', '.tttttll..', '.tttt..lk.', '.TTTT..kk.'],
                -2: ['....ttl...', '.ttttTl...', '.ttt..l...', '.TTTT.kk..'],
                -3: ['....tl....', '.tttTl....', '.tttTl....', '.TTTTkk...']},
        'boy': {0: ['.ttt...k', '.ttttllk', '.TTTLLLk'],
                -1: ['...tll..', '.tttt.l.', '.TTTT.kk'],
                -2: ['...tll..', '.ttt.l..', '.TTT.kk.'],
                -3: ['...tl...', '.tttl...', '.TTTkk..']}}
#      the near arm from the shoulder, one length in every pose: (column, row) from the top left corner of the top part. The hand rests on the knee or the thigh, and never goes behind the body
KNEE = {'cyc': ((2, 7), (2, 8), (2, 9), (3, 9), (4, 9), (5, 9), (6, 9), (7, 9)), 'mom': ((3, 6), (3, 7), (3, 8), (4, 9), (5, 9), (6, 9), (7, 10)),
        'dad': ((2, 7), (2, 8), (2, 9), (3, 9), (3, 10), (4, 10), (5, 10), (6, 11)), 'boy': ((1, 6), (1, 7), (2, 7), (3, 8), (4, 8), (5, 8))}
#      the same with the knees drawn up: the forearm lies across them
BENT = {'cyc': ((2, 6), (2, 7), (2, 8), (2, 9), (3, 9), (4, 9), (5, 9), (6, 9)), 'mom': ((3, 6), (3, 7), (3, 8), (3, 9), (4, 9), (5, 9), (5, 10)),
        'dad': ((2, 6), (2, 7), (2, 8), (2, 9), (3, 9), (4, 9), (5, 9), (6, 9)), 'boy': ((1, 5), (1, 6), (1, 7), (2, 7), (3, 7), (4, 7))}
SLEEVE = dict(cyc=5, mom=1, dad=5, boy=3)
FOOT = 60
SITS = dict(cyc=(6, CYC), mom=(17, MOM), dad=(28, DAD), boy=(40, BOY))


def sit(T, k, seat=0, feet=0, lean=0, turn=False, nod=False):
    """One of the four. seat, feet: how many columns the body and the feet have slid on; no part ever leaves its row. lean: how far the top leans forward.
    turn: looks back over the shoulder, and the shoulders turn with the head; nod: the head lowered."""
    x, coat = SITS[k]
    head, top, bent = HEADS[k], seat + lean, feet < seat
    first = FOOT + 1 - len(head) - len(SHIRT[k]) - len(LEGS[k][0]) + (k != 'mom')          # shirt and seat share a row, but for the dress
    if not bent:
        T.sprite(LEGS[k][feet - seat], x + seat, FOOT, coat)
    shirt, under = SHIRT[k], first + len(head) + len(SHIRT[k]) - 1
    if turn:
        T.sprite(shirt[3:], x + top, under, coat)
        T.sprite(['...sso...', '...oooo..', '..ooooo..'], x + top, under - 2, coat, True)
    else:
        T.sprite(shirt, x + top, under, coat)
    if bent:                                                             # a drawn-up knee stands in front of the shirt
        T.sprite(LEGS[k][feet - seat], x + seat, FOOT, coat)
    T.sprite(head, x + top, first + len(head) - 1 + nod, coat, turn)
    way = BENT[k] if bent else KNEE[k]
    if len(way) != len(KNEE[k]) or any(max(abs(a - c), abs(b - d)) != 1 for (a, b), (c, d) in zip(way, way[1:])):
        raise ValueError(f'{k}: the arm is not one whole arm')
    for i, (a, b) in enumerate(way):
        T.dot(x + top + a, first + b, *coat['A' if i < SLEEVE[k] else 'a' if i < len(way) - 1 else 'H'])


# ---- the dog, facing right
COAT = dict(b=('ks_hair', 1.0), w=('ks_lastsnow', 8), v=('ks_lastsnow', 6.4), n=('ks_hair', 0), e=('ks_hair', 5.4), p=('ks_coral', 5.6), y=('ks_dog', 7), g=('ks_hair', 2.2))
SIT = ['.....bb...', '....gbbb..', '....gbebww', '....gbwwwn', '....bbww..', '..bbbbww..', '.bbbbbww..', 'bbbbbbw.w.', 'wbbbb.w.w.']
SQUINT = SIT[:2] + ['....gbgbww'] + SIT[3:]
PANT = SIT[:4] + ['....bbwwp.'] + SIT[5:]
WAG = PANT[:6] + ['wbbbbbww..', 'bbbbbbw.w.', '.bbbb.w.w.']
#      running, all of it level from the shoulder to the rump, head and tail up, the paws on one row: stretched out, gathered, and gathered one column shorter to fit between the rock and the edge; the far legs (g, v) a tone off
RUN = (['.......bb...', '.w....gbbb..', '.b....gbebw.', '.b....gbwwwn', '.bbbbbbbww..', '.bbbbbbbww..', '.bbbbvvvwww.', 'bbg.....v.w.', 'w.v......v.w'],
       ['......bb...', '.w...gbbb..', '.b...gbebw.', '.b...gbwwwn', '.bbbbbbww..', '.bbbbbbww..', '.bbbbvvww..', '..bbg.vw...', '....wvvw...'],
       ['.....bb...', '.w..gbbb..', '.b..gbebw.', '.b..gbwwwn', '.bbbbbww..', '.bbbbbww..', '.bbbvvww..', '..bg.vw...', '...wvvw...'])
LOOKS = dict(sit=SIT, squint=SQUINT, pant=PANT, wag=WAG, run0=RUN[0], run1=RUN[1], run2=RUN[2])


def dog(T, x, foot, look, flip=False):
    rows = LOOKS[look]
    w = max(map(len, rows))
    T.lift((XX >= x + 1) & (XX <= x + w - 2) & (YY == foot + 1), -.8)
    T.sprite([r.ljust(w, '.') for r in rows], x, foot, COAT, flip)


# ---- the bicycle, leaning on a stone in the sun
def bicycle(T, x, foot):
    ring = ['.xxx.', 'x...x', 'x...x', 'x...x', '.xxx.']
    T.sprite(['..vvv..', '.vvvvv.', 'uvvvvuu', 'uuvuuuu'], x + 5, foot, dict(v=(ROCK, 6.4), u=(ROCK, 4.2)))
    for dx in (0, 10):
        T.sprite(ring, x + dx, foot, dict(x=('ks_steel', 1.4)))
    for a, b in ((2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (4, 3), (4, 4), (5, 5), (6, 5), (7, 5), (8, 5), (9, 5), (7, 3), (8, 4), (10, 4), (11, 3), (12, 2), (10, 6)):
        T.dot(x + a, foot - b, 'ks_cloth_teal', 5.4)
    for a, b in ((3, 6), (4, 6), (9, 7), (10, 7)):
        T.dot(x + a, foot - b, 'ks_hair', 1)


# ---- the story, pose by pose (32 poses, two to a beat of three frames)
#      scooting, by the legs alone: the heels come close and the body leans forward, the body slides up to the heels, the legs go out again. Pose by pose (body, feet, lean), in columns.
#      On the way back the heels push, the body slides back and the legs follow
SCOOT = {'boy': ((0, -1, 1), (2, -1, 0), (3, 1, 0), (3, 3, 0)), 'dad': ((0, -1, 1), (2, -1, 0), (3, 1, 0), (3, 3, 0)),
         'mom': ((0, -1, 1), (1, -1, 0), (1, 3, 0), (3, 3, 0), (3, 4, 0), (4, 4, 0)), 'cyc': ((0, -1, 1), (1, -1, 0), (1, 3, 0), (3, 3, 0), (3, 5, 0), (5, 5, 0))}
HOME = {'boy': ((3, 0, 0), (2, 0, 0), (1, 0, 0), (0, 0, 0)), 'dad': ((3, 0, 0), (2, 0, 0), (1, 0, 0), (0, 0, 0)),
        'mom': ((2, 4, 0), (2, 2, 0), (0, 2, 0), (0, 0, 0)), 'cyc': ((3, 5, 0), (3, 3, 0), (1, 3, 0), (1, 1, 0), (0, 1, 0), (0, 0, 0))}
#      the first pose of each one's way there, the far end first, and of the way back
GO = {'boy': 6, 'dad': 9, 'mom': 12, 'cyc': 15}
BACK = {'cyc': 22, 'mom': 26, 'dad': 27, 'boy': 28}
#      the dog: column, row of its paws, what it does, looks left
DOG = {0: (18, 44, 'sit', True), 3: (18, 44, 'squint', True), 5: (19, 44, 'run1'), 6: (24, 44, 'run0'), 7: None, 11: (50, 44, 'run0'), 12: (52, 55, 'run0', True), 13: (53, 56, 'run1', True),
       14: (53, 58, 'sit', True), 17: (53, 58, 'pant', True), 18: (53, 58, 'wag', True), 19: (53, 58, 'pant', True), 20: (53, 58, 'wag', True), 21: (53, 58, 'pant', True), 22: (53, 58, 'wag', True),
       23: (54, 55, 'run1', True), 24: (55, 44, 'run2', True), 25: None, 29: (29, 44, 'run0', True), 30: (21, 44, 'run1', True), 31: (18, 44, 'run0', True)}


def seat(k, p):
    """How far the body and the feet of one of the four have slid at pose p, and how far the body leans."""
    go, back = p - GO[k], p - BACK[k]
    if back >= 0:
        return HOME[k][min(back, len(HOME[k]) - 1)]
    return SCOOT[k][min(go, len(SCOOT[k]) - 1)] if go >= 0 else (0, 0, 0)


def dust(T, p):
    """A pixel or two of dust at the heels while a body slides."""
    for k in SITS:
        (a, b, _), before = seat(k, p), seat(k, p - 1)
        if a != before[0] and b < a:
            row = LEGS[k][b - a][-1]
            x = SITS[k][0] + a + len(row.rstrip('.'))
            T.lift(((XX == x) & (YY == FOOT)) | ((XX == x + 1) & (YY == FOOT + 1)), 1.4)


def play(T, p):
    d = at_pose(DOG, p)
    for k in SITS:
        sit(T, k, *seat(k, p), turn=k == 'cyc' and p in (8, 9, 10), nod=k == 'cyc' and p == 13)
    if d and d[1] > 44:
        dog(T, *d)


def scene(p, art):
    T = Tones()
    land(T, art, p)
    bicycle(T, 1, 42)
    dust(T, p)
    d = at_pose(DOG, p)
    if d and d[2].startswith('run'):                                    # the short shadow under the paws
        T.lift((XX > d[0] + 1) & (XX < d[0] + 9) & (YY == d[1] + 1), -.7)
    if d and d[1] == 44:
        U = Tones()
        dog(U, *d)
        U.lift(XX < pool_left(edge(p))[43], 1.2 * (1 - cloud(p)))
        U.over(T)
    stalk(T, art, p)
    cap(T, art)
    U = Tones()
    play(U, p)
    U.lift(XX < round(edge(p)), 2 * (1 - cloud(p)))                      # who sits in the sun is lit by the column, not by the row
    U.over(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the shade')


if __name__ == '__main__':
    skies = {'the cap in shade': [(y, pk.shade(ROCK, s)) for y, s in ((0, .8), (12, 1.1), (25, 1.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
