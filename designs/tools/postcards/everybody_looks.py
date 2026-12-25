"""everybody-looks: a row of people at the beach take pictures of the pink clouds over the dunes while three dolphins leap behind their backs, and only a baby sees them; one of the Delaware series, held for the week of 28 May 2029, on a 64x64 LED panel.

The picture. Sunrise at Rehoboth Beach, seen along the sand. At the left the dunes with their grass, and over them banks of cloud that the sun has turned pink. The sand is still violet grey, for the sun has not reached it. At the right the sea, gold from the horizon on, brightest under the pink sky and in a broad path of light, with a few strokes of mauve and pink given back from above, and a thin wave with a strip of wet sand that has the colour of the sky. Between the two stand seven people, all turned to the dunes and all with a phone held up: farther off an old man with a white beard in teal, a fair-haired woman in a coral dress and a woman with short black curls in green; nearer to us a child in light blue and shorts, a white-haired woman in plum, a stout red-bearded man in a blue pullover and green shorts, and last a tall dark-haired man in mint. He holds a baby in yellow on his arm, and the baby looks over his shoulder the other way. Behind their backs, on the gold, dolphins.

Why it is seen from the side. Dunes and sea lie on two sides of the people; only a look along the beach has both, and both directions of looking, in one picture. The people stand at two depths, four in front and three behind, every one whole with ground round them.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The first dolphin comes up far out, arcs and goes in; the baby has seen it, its hand still at its chest. At the second, nearer one its arm goes out, and there it stands in the first frame, pointing. At the third, nearest of all, it bounces up and down. The man pats its back and does not turn round. One after another the people hold their phones a little higher, the child goes up on its toes, the old man takes a step for a better view, a blue screen lights up pink now and then. Then the sea is flat again, and now the woman with the curls lowers her phone to her chest and looks round. The baby is still pointing. She sees gold water, turns back and lifts her phone.

How the loop closes. The baby takes its arm in, everybody is as they were, and the next dolphin comes up. It stands for another of the same group, which travels past in a string, and not for the first one come back.

The face. The light text pair stands on the deep mauve sky over the pink; the clouds pile up at the left edge and pass below the date. Dunes, people, sea and dolphins are the same as in the art version and stand four rows lower. Nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. Delaware Department of Natural Resources and Environmental Control: dolphins are commonest off Delaware in summer and can be seen from March to October, in groups of about 15 to 30, sometimes leaping clear of the water and in sight of the beaches; its volunteers have planted Cape American beachgrass on the dunes since 1990, and its stalks break under feet, so nobody here stands on the dune. NOAA Fisheries: the common bottlenose dolphin is 6 to 13 feet long, 1.8 to 4 m, grey, darker on the back and light on the belly, and lives close to shore as well as far out. A sunrise table for Rehoboth Beach gives 5:38 in the morning for 31 May. By calculation it rises there in the north-east, over the sea, so its light falls on the clouds over the land.

Sizes. In front about 9 px to the metre: the man is 17 rows, the two beside him 14 and 15, the child 11. The three behind are 13 rows. A dolphin is 14 columns long at the top of its leap; at 2.7 m that is 5 px to the metre, so it swims nearly twice as far away as the front row.

Where it departs from them. Dolphins are seldom so near a beach, and they are drawn nearer and larger than anybody there would have them; three clean leaps in five seconds are luck. A leap lasts about a second in life and nearly two here. Two depths of people stand closer in size than they would. The phones are twice too large, or nobody would see one. The baby's head is as large as a grown-up's from afar. No building, pier or sign of the town is shown.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'everybody-looks'
FRAMES, SPEED = 48, 200
META = {"title": "The Other Way", "category": "creative",
        "description": "Sunrise at Rehoboth Beach, Delaware. A row of people on the sand hold up their phones to the pink clouds over the dunes. Behind their backs, in the gold water, three dolphins leap one after another. Only a baby on a shoulder sees it, and points. "
                       "#delaware #dolphins #beach #sunrise #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_pinkdune': pk.make_ramp(['#4A3A68', '#8E5C8C', '#D8829C', '#F8AEAC', '#FFD8C0', '#FFF6E4']),
    'dl_goldlight': pk.make_ramp(['#6E4458', '#B8703C', '#E6A23C', '#FCC250', '#FFE08C', '#FFF8D6']),
    'dl_violetsand': pk.make_ramp(['#362C40', '#625260', '#8E7A7C', '#BAA39A', '#E0CAB6', '#FFF0DE']),
    'dl_blueglow': pk.make_ramp(['#070C22', '#10245A', '#2850A8', '#5C90E0', '#A6CCF8', '#EEFAFF']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'dl_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'dl_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('dl_pinkdune', 'dl_goldlight',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan, in the rows of the face; the art version stands UP rows higher
UP = {False: 0, True: 4}
SKY = 34                                                                 # the first row of the sea
P, S, B, G = 'dl_pinkdune', 'dl_goldlight', 'dl_violetsand', 'dl_livewoods'
STOPS = {False: ((0, 0), (25, .2), (28, 1.4), (33, 4.0)), True: ((0, 0), (12, .2), (22, 1.2), (29, 3.6))}


def shore(y):
    """The column of the water's edge in a row of the face: the beach runs away from us between dunes and sea."""
    return 37.0 + (y - SKY) * .33


def backdrop(T, p, art):
    u = UP[art]
    y = YY + u
    glow = np.clip((XX - 36) / 27, 0, 1) * np.interp(y, (25, 33), (0, 3.2))
    T.put(y < SKY, P, whole(np.interp(YY, *zip(*STOPS[art])) + glow, 4))
    clouds(T, art)
    sea(T, p, u)
    sand = (y >= SKY + 1) & (XX < np.floor(shore(y) + 1.4 * vn(y / 4.0, 0, 1.0, 8) - .7) - (y > 42))
    T.put(sand, B, whole(np.interp(y, (35, 48, 67), (3.2, 3.0, 3.4)) + .5 * (vn(XX / 5.0, y / 1.3, 1.0, 4) > .62), 2))
    T.put(sand & (XX >= shore(y) - 1.6 - (y - SKY) * .2 - (y % 3 == 1)), P, whole(np.interp(y, (35, 67), (3.0, 3.6)), 2))     # the wet sand has the colour of the sky
    dunes(T, u)


# the clouds over the dunes: banks with a level foot, from the back to the front: row of the foot, then the heads as (column, half width, height)
BANK = {False: ((14, ((-2, 9, 6), (4, 5, 4))), (20, ((-1, 8, 7), (8, 6, 4.4))), (25, ((2, 8, 6), (10, 7, 3.6))), (28, ((15, 8, 2.4), (24, 6, 1.4))), (31, ((33, 6, 1.4),))),
        True: ((10, ((9, 9, 6), (19, 8, 4), (27, 5, 2))), (16, ((1, 9, 7), (13, 10, 6), (25, 9, 5), (35, 6, 2.4))), (22, ((4, 9, 5), (15, 8, 3.6), (26, 6, 2.6), (43, 5, 1.4))))}


def clouds(T, art):
    """Lit from the right, where the sun comes up; the feet are level and in shade."""
    for k, (foot, heads) in enumerate(BANK[art]):
        x = np.arange(N)
        h = np.max([a * np.sqrt(np.clip(1 - ((x - c) / w) ** 2, 0, 1)) for c, w, a in heads], 0)
        h = np.where(h > 0, h + np.clip(h / 3, 0, 1) * (1.6 * vn(x / 2.3, 0, 1.0, 30 + k) - .5), 0)
        top = np.floor(foot - h + .5)
        body = (YY >= top) & (YY <= foot) & (h > .6)
        deep = YY - top
        right = np.concatenate([top[2:], [99, 99]]) - top                  # a side that falls away to the right has the sun
        T.put(body, P, 5.0)
        T.put(body & (deep < 2 + (right > 0) * 2) & (deep < h - 1.5), P, 6.0)
        T.put(body & (right > 1) & (deep < 2) & (h > 3), P, 7.2)
        T.put(body & (YY > foot - 1.6) & (h > 2.4), P, 4.4)


#      the light on the water, level strokes that shift by a pixel to and fro, each in its own time: row, first column, length, step of the gold, or of the sky's pink where it is given back
GLINT = ((37, 54, 7, 8.4), (39, 47, 5, 6.8), (41, 56, 6, 8.2), (43, 48, 5, 3.0, P), (45, 57, 5, 8.0), (47, 50, 6, 7.0), (49, 55, 4, 4.0, P), (51, 57, 6, 7.8), (53, 48, 5, 6.6), (55, 54, 4, 3.0, P),
         (57, 57, 5, 7.6), (59, 48, 5, 6.6), (61, 55, 6, 7.4), (63, 50, 4, 3.4, P), (65, 56, 5, 7.0), (67, 51, 5, 6.4))


def sea(T, p, u):
    """Gold, brightest under the horizon and in a broad path of light that comes toward us at the right; between path and shore it goes over into orange."""
    y = YY + u
    path = np.clip(1.25 - np.abs(XX - 58) / (6 + (y - SKY) * .12), 0, 1)
    T.put((y >= SKY) & (XX >= shore(y) - 2), S, whole(np.interp(y, (34, 36, 40, 52, 67), (7.0, 6.0, 4.8, 4.2, 3.7)) + 1.0 * path, 2))
    for i, (r, x, n, st, *own) in enumerate(GLINT):
        a = x + ((p + 3 * i) % 16 < 8)
        T.put((y == r) & (XX >= a) & (XX < a + n), own[0] if own else S, st)
    e = np.floor(shore(y) + 1.4 * vn(y / 4.0, 0, 1.0, 8) - .7)
    T.put((y >= SKY + 2) & (XX <= e) & (XX >= e - (y > 42)), P, 8.6)                                             # the last thin edge of a wave
    T.put((y >= SKY + 6) & (XX == e + 1) & (vn(y / 2.0, 0, 1.0, 2) > .4), P, 6.4)


def crest(x):
    return np.interp(x, (0, 5, 11, 18, 25, 34), (29, 28.4, 30.4, 30.2, 32.4, 34.6))


def dunes(T, u):
    y = YY + u
    foot = np.interp(XX, (0, 12, 24, 34), (45, 41, 37, 35))
    T.put((y >= np.floor(crest(XX))) & (y < foot) & (XX < 36), B, whole(np.interp(y - crest(XX), (0, 2, 10), (6.0, 4.8, 3.8)), 2))
    for x, k in ((0, 0), (5, 1), (10, 0)):      # tufts of dune grass on the crest
        rows = (['b....', 'b..b.', '.b.b.b', '.bgbg', '..gg'], ['..b..', '..b.b', 'b.b.b', '.ggg'], ['.b.b', '.ggb', '..g'])[k]
        T.sprite(rows, x, int(crest(x + 2)) + 1 - u, {'b': (G, 4.6), 'g': (G, 3.0)})


# ---- the people, all facing left. s skin, m its shade, e eye, r hair, R its light, c shirt, a the near sleeve, t trousers, u the far leg, k shoe
def ink(skin, tone, hair, h, shirt, legs, shoe):
    return dict(s=(skin, tone), m=(skin, tone - 1.0), e=('dl_hair', .4), r=(hair, h), R=(hair, h + 1.2), c=shirt, a=(shirt[0], shirt[1] - 1.2),
                t=legs, u=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.4))


WHO = {
    'child': ink('dl_skinolive', 5.4, 'dl_hair', 3.4, ('dl_shirtblue', 6.0), ('dl_denim', 2.0), ('dl_cloth_white', 7.0)),
    'granny': ink('dl_skinchestnut', 4.8, 'dl_hair', 9.0, ('dl_cloth_plum', 4.4), ('dl_greystone', 7.0), ('dl_hair', 3.0)),
    'stout': ink('dl_skinlight', 5.8, 'dl_ginger', 4.0, ('dl_denim', 3.4), ('dl_mosswool', 4.4), ('dl_dog', 3.0)),
    'father': ink('dl_skincoffee', 4.7, 'dl_hair', .6, ('dl_seaglaze', 6.6), ('dl_denim', 1.8), ('dl_cloth_white', 7.0)),
    'old': ink('dl_skinlight', 5.6, 'dl_hair', 9.0, ('dl_cloth_teal', 4.4), ('dl_greystone', 1.6), ('dl_cloth_white', 7.0)),
    'blond': ink('dl_skinlight', 5.8, 'dl_straw', 6.0, ('dl_coral', 5.0), ('dl_skinlight', 5.2), ('dl_hair', 3.0)),
    'curls': ink('dl_skinumber', 6.0, 'dl_hair', .8, ('dl_cloth_green', 5.0), ('dl_cloth_white', 6.4), ('dl_hair', 2.0)),
}
HEAD = {
    'child': ['.rRr..', '.srrr.', '.sesr.', 'sssrr.', '.sss..'],
    'granny': ['..RRr.', '.srRr.', '.sesr.', 'ssssr.', '.sss..', '..mm..'],
    'stout': ['.rRrr.', '.ssrrr', '.sesrr', 'ssssrr', '.rrrs.', '..mm..'],
    'father': ['.rrrr.', '.ssrrr', '.sesrr', 'sssssr', '.ssssr', '..mmc.'],
    'old': ['.RRr..', '.ssrr.', '.sesr.', 'sssRr.', '.RRR..'],
    'blond': ['.rRRr.', '.ssRrr', '.sesrr', 'sssrrr', '.ss.rr'],
    'curls': ['.rrrr.', '.ssrrr', '.sessr', 'ssssrr', '.sss..'],
}
SHIRT = {'child': ['.cccc.'] * 3, 'granny': ['.cccc.', '.ccccc', '.ccccc', '.cccc.'], 'stout': ['.ccccc', 'cccccc', 'cccccc', 'cccccc'], 'father': ['.ccccc'] * 4 + ['.cccc.'],
         'old': ['.cccc.'] * 4, 'blond': ['.cccc.'] * 5, 'curls': ['.cccc.'] * 4}
LEGS = {'child': ['.tttt.', '.ss.ss', '.kk.kk'], 'granny': ['.ttuu.'] * 3 + ['.kkKK.'], 'stout': ['.ttttt', '.tt.tt', '.ss.ss', '.ss.ss', '.kk.kk'],
        'father': ['.tttt.'] + ['.ttuu.'] * 4 + ['.kkKK.'], 'old': ['.ttuu.'] * 3 + ['kkKK..'], 'blond': ['.t.u..', '.t.u..', '.k.K..'], 'curls': ['.ttuu.'] * 3 + ['.kkKK.']}
#      arms, from the nose's column and the row of the shoulders: a sleeve, s skin; then the phone's upper left corner
ARM = {'hold': ('a2,0 a1,1 a0,1 s-1,0 s-2,-1 s-2,-2 s-3,-2', (-3, -5)),
       'high': ('a2,0 a1,0 a0,1 s-1,0 s-1,-1 s-2,-2 s-2,-3 s-3,-3', (-3, -6)),
       'small': ('a2,0 a1,0 a0,1 s-1,0 s-2,-1 s-3,-1', (-3, -4)),
       'sleeve': ('a2,0 a1,1 a0,2 a-1,1 a-1,0 a-2,-1 s-2,-2 s-3,-2', (-3, -5)),
       'down': ('a3,0 a3,1 a2,2 s1,2 s0,2 s-1,1 s-2,1', (-2, -2))}


def person(T, who, x, foot, arm, look=0, toes=False, flash=False):
    """x: the column of the nose. look: 0 to the dunes, 1 to the sea."""
    C = WHO[who]
    head = [q[::-1] for q in HEAD[who]] if look else HEAD[who]
    legs = ['.tttt.', '.ss.ss', '.ss.ss', '.k..k.'] if toes else LEGS[who]
    T.sprite(head + SHIRT[who] + legs, x, foot, C)
    y = foot - len(SHIRT[who] + legs) + 1
    path, (a, b) = ARM[arm]
    phone(T, x + a, y + b, flash)
    for q in path.split():
        i, j = map(int, q[1:].split(','))
        T.dot(x + i, y + j, *C[q[0]])


def phone(T, x, y, flash=False):
    T.put(box(x, y, x + 1, y + 2), 'dl_denim', .8)
    T.dot(x + 1, y + 1, *((P, 8.4) if flash else ('dl_blueglow', 7.0)))


# ---- the baby on the shoulder, looking to the right. n its nose, y the suit, d the suit's shade, s its near leg and k the shoe, f and K the far ones, a its arm, H its hand; M the father's sleeve, B his hand
BABY = dict(s=('dl_skinchestnut', 5.4), n=('dl_skinchestnut', 4.8), h=('dl_hair', 1.4), e=('dl_hair', .4), y=('dl_cloth_yellow', 6.0), d=('dl_cloth_yellow', 4.4),
            a=('dl_skincoffee', 4.4), H=('dl_skincoffee', 3.6), M=('dl_seaglaze', 5.2), B=('dl_skincoffee', 4.7),
            f=('dl_skinchestnut', 4.4), k=('dl_cloth_teal', 5.0), K=('dl_cloth_teal', 3.6))
SUIT = ['..hhh.', '.hssss', '.ssses', '.sssssn', '.hssss', 'yyyyy', 'yyyyy', 'yyyyy', 'ddddd', '.dddd', '.f..s', '.f..s', '.KK.kk']
REACH = {'out': 'a5,6 a6,6 a7,6 H8,6 H9,6 H9,5', 'in': 'd1,5 d1,6 a2,6 a3,6 a4,6 H5,6 H5,5'}
#      his arm: level under the seat; or the hand on the baby's back, and there a row higher
HOLD = ('M-1,7 M-1,8 M0,8 M1,8 M2,8 B3,8 B4,8', 'M-1,7 M-1,8 M-1,9 M0,8 M0,7 B1,7 B2,7 B1,6 B2,6', 'M-1,7 M-1,8 M-1,9 M0,8 M0,7 M0,6 B1,6 B2,6 B1,5 B2,5')


def baby(T, x, y, arm, hold=0, hop=0):
    """x: the first column of its back, y: the row of its crown. hop: it bounces on his arm, which goes with it, by a row."""
    T.sprite(SUIT, x, y + len(SUIT) - 1 - hop, BABY)
    for q in (REACH[arm] + ' ' + HOLD[hold]).split():
        i, j = map(int, q[1:].split(','))
        T.dot(x + i, y + j - hop, *BABY[q[0]])


# ---- the dolphins, facing right, in six views
FISH = dict(D=('dl_steel', 2.4), F=('dl_steel', 1.8), m=('dl_steel', 4.2), p=('dl_steel', 7.0), b=('dl_steel', 3.4), k=('dl_steel', 0))
LEAP = {
    'nose': ['.....bb', '..DDkb.', '.DDDmp.', 'DDDmp..'],
    'rise': ['.........bb', '.......DDb.', '......DDkm.', '.....DDDmp.', '..FFDDDmp..', '...FDDmpp..', '...DDDmp...', '...DDmp....', '..DDmp.....'],
    'climb': ['............b', '......F..DDbb', '......FFDDkm.', '.....DDDDDmp.', '...DDDDmmpp..', '..DDDmppp....', '.DDmp........', 'FFm..........', '.FF..........'],
    'top': ['......F.......', '......FFD.....', '...DDDDDDDDD..', '..DDDmmmmDDkD.', '.DDmppppppmmbb', 'FDm...pppp....', 'FF............'],
    'fall': ['FF............', '.FDD....F.....', '..mDDDDFF.....', '..pmmDDDDD....', '...pppmmDDD...', '......pppDDD..', '........pmkD..', '..........mmb.', '............bb'],
    'in': ['FFF.......', '.FDD...F..', '..mDDDFF..', '..pmDDDD..', '...pmmDDD.', '....ppmDD.', '......pmDD', '.......pmD'],
}
VIEWS = ('nose', 'rise', 'climb', 'top', 'fall', 'in')
AT = {'nose': (0, -4), 'rise': (1, -9), 'climb': (2, -12), 'top': (4, -12), 'fall': (4, -11), 'in': (7, -8)}       # column and first row, from where the nose came up
#      each dolphin: the pose in which its nose comes up, the column, the row of the water
TURN = ((24, 46, 47), (29, 46, 58), (2, 46, 62))


def dolphins(T, p, u):
    for first, x, water in TURN:
        t = (p - first) % BEATS
        if t < len(VIEWS):
            dx, dy = AT[VIEWS[t]]
            rows = LEAP[VIEWS[t]]
            T.sprite(rows, x + dx, water + dy - u + len(rows) - 1, FISH)
        if t in (0, 1, 2, 5, 6, 7, 8):                                    # a low splash where it comes out and where it goes in
            a = x + (2 if t < 3 else 13)
            if t in (0, 1, 5, 6):
                T.put(box(a - 1, water - u, a + 5, water - u), S, 8.4)
            if t in (1, 6):
                for dx, dy in ((-3, 1), (-2, 3), (6, 2), (8, 1)):         # loose drops, low on both sides
                    if a + dx > shore(water - dy) + 6:                    # never near the foam or the baby
                        T.dot(a + dx, water - dy - u, S, 8.4)
            if t in (2, 7, 8):
                T.put(box(a - 2, water - u, a, water - u) | box(a + 4, water - u, a + 6, water - u), S, 7.0)


QUEUE = (('old', 7, 47, 'hold'), ('blond', 16, 45, 'hold'), ('curls', 26, 44, 'hold'), ('child', 5, 61, 'small'), ('granny', 14, 62, 'hold'), ('stout', 23, 61, 'hold'), ('father', 33, 62, 'sleeve'))


# the arms on the pixels they are drawn on: shoulder, elbow, hand; every pose of one person has one length
ARMS = {'the row': (6.4, {'hold': ((2.3, .2), (.4, 1.4), (-2, -1.9)), 'high': ((2.3, .2), (.2, .9), (-1.9, -2.8)), 'down': ((3, .1), (2.4, 2.1), (-1.5, 1.2))}),
        'the child': (5.0, {'small': ((2, 0), (.2, 1), (-2.1, -.8))}),
        'the father': (7.0, {'sleeve': ((2.3, .2), (.2, 1.7), (-2.1, -1.9)), 'rest': ((-1.4, 5.8), (-1.2, 8.2), (3.5, 8)), 'pat': ((-1.4, 5.8), (-1, 9), (1.6, 6.4)), 'pat higher': ((-1.4, 5.8), (-1, 8.8), (1.6, 5.4))}),
        'the baby': (4.8, {'out': ((4.1, 6), (6.4, 6), (8.7, 5.7)), 'in': ((1, 5.1), (1.1, 6.2), (5, 5.5))})}
for _who, (_long, _poses) in ARMS.items():
    for _pose, (_a, _b, _c) in _poses.items():
        if abs(np.hypot(_a[0] - _b[0], _a[1] - _b[1]) + np.hypot(_b[0] - _c[0], _b[1] - _c[1]) - _long) > .4:
            raise ValueError(f'an arm of {_who} has another length in pose {_pose}')


# ---- the story, pose by pose
#      who holds the phone higher, and in which poses; who takes a picture when; where the woman in green looks; the baby's arm; the father's hand
HIGHER = {'blond': (5, 15), 'granny': (7, 19), 'stout': (17, 28), 'old': (11, 22), 'curls': (23, 30), 'father': (0, 0), 'child': (9, 25)}
FLASH = {'blond': 14, 'granny': 18, 'stout': 27, 'old': 6, 'child': 24, 'father': 22}
LOOK = {0: 0, 14: 1, 20: 0}
POINT = {0: 'out', 21: 'in', 29: 'out'}
PATS = {0: 0, 9: 1, 10: 2, 11: 1, 12: 2, 13: 0}


def scene(p, art):
    p = p % BEATS
    u = UP[art]
    T = Tones()
    backdrop(T, p, art)
    dolphins(T, p, u)
    for who, x, foot, arm in QUEUE:
        raised = p in range(*HIGHER[who])
        kw = {}
        if who == 'curls':
            kw['look'] = at_pose(LOOK, p)
            if 12 <= p < 21:
                arm, raised = 'down', False
        if who == 'child':
            kw['toes'] = raised
            raised = False
        if who == 'old':
            x -= p in range(9, 23)
        person(T, who, x, foot - u, 'high' if raised else arm, flash=p == FLASH.get(who), **kw)
    baby(T, 38, 45 - u, at_pose(POINT, p), at_pose(PATS, p), int(p in (3, 5, 7)))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the other way')


if __name__ == '__main__':
    skies = {'the mauve sky': [(y, pk.shade('dl_pinkdune', s)) for y, s in ((0, 0), (25, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
