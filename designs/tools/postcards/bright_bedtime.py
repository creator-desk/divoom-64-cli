"""bright-bedtime: one of the Sweden series, for 19 June 2028. Ten in the evening in a cottage on an island near Stockholm, and it is as bright as day; a father pins a dark blanket over the window for a child wide awake in bed, the room goes dark, and all the little moth holes in the blanket shine like stars. For a 64x64 LED panel.

The picture. A small bedroom with upright panelling, seen from the side: at the left a wooden bed, in it a child with black curls and yellow pyjamas, sitting upright before a teal pillow with the legs under the red striped cover and a cream-coloured soft bear in the arms, smiling; at the right the father, dark brown, black hair, a short beard, green jersey, jeans and socks, on a low stool, reading from a wide open picture book that he holds up in both hands: two cream pages, a boat with a red sail, a teal cover. Between them the window, and over it a plain dark blue wool blanket with one lighter stripe at the hem, on three nails. Gold day stands behind it: it shows where the cloth sags between the nails, down both sides and under the hem, and in eleven holes, which have the same gold. Behind the blanket lie the low sun, water and a small island with spruces. A rag rug on the boards. The art version shows the two slopes of the roof and a shelf with books and a toy boat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The film opens in the dark room, the father reading aloud, the child, bear in arms, smiling up at the stars. The right corner of the blanket slips off its nail and swings down, and the day pours in: over the floor, the bed, the roof. The child sets the bear on the cover, beams and bounces, arms spread wide and low, palms open. The father looks up from the book, gets up and lays it open on the stool. He takes the corner at the height of his head and the edge of the cloth at his chest, walks back with it to the end of the window, reaches up on his toes and hangs it on its nail. The room dims by small steps, the child takes the bear back and smiles at the stars, and he smooths the edge of the cloth, picks up the book, sits down and reads on.

How the loop closes. The corner that slipped is back on its nail, he is back on his stool with the book, and the child looks at the stars, until the corner slips again.

The holes. Each is open wherever the cloth hangs smooth before the window, in the bright room too, a little paler there; those in the loose half go when it falls into folds and are back together when it is stretched again.

The light. The wall with the window has its back to the day, so it stays dark in both states, and the clock stands on it: above row 28 of the clock version it has one tone in every frame. The day falls on what faces the window. The cloth uncovers and covers the window by one top edge of a fixed length between the middle nail and the loose corner; the room brightens in five steps and darkens in eight.

Facts, each from a page that was read. An almanac service's table for Stockholm: on 19 June (2026) the sun sets at 22:07 and civil twilight lasts until 23:39, so at ten the sun is still just up, and the gold is direct light. Swedish weather service: at midsummer it never gets quite dark anywhere in Sweden, dusk passes straight into dawn. Norrbotten museum: a pine pull-out bed 179 cm long and 72 cm wide. Jamtli museum, maintenance plan of an old farm: many of its windows about 90 by 90 cm, the largest measured 97 by 134 cm.

Sizes. About 13 px to the metre: the father is 25 px or 1.9 m, the bed 28 px over its posts, a grown-up's, with the child drawn a little larger than life because it is nearer to us. The blanket is 29 by 19 px, 2.2 by 1.5 m. The window is 31 by 19 px, about two and a half times as wide as the widest of the museum's plan, so that the blanket can be a sky. A hole of one pixel would be 8 cm: far larger than any moth's work.

Where it departs from life. The holes would throw small round suns on the opposite wall, which is where we are. One blanket does not darken a room so well. Nobody here is a real person, the cottage is none in particular, and there is no lettering on the books.

The tune, "Much Too Light to Sleep", F major, is our own: a lullaby in long and short notes that skips, a broad chord while the blanket goes up, single high notes for the holes, and the skipping again, slow and soft.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bright-bedtime'
FRAMES, SPEED = 48, 200
META = {"title": "Bedtime", "category": "cartoon",
        "description": "Ten in the evening on an island near Stockholm, and it is as bright as day. A father pins a dark blanket over the window for a child who is wide awake. The room goes dark, and all the little moth holes in the blanket shine like stars. Now they are both wide awake. "
                       "#sweden #bedtime #summernight #stars #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_birchgold': pk.make_ramp(['#26381E', '#5A7228', '#9CAA34', '#DCCA4C', '#F8EA90', '#FFFCE0']),
    'sv_longgold': pk.make_ramp(['#2C3C58', '#6C6672', '#BA9068', '#F0BE68', '#FCE09A', '#FFF8DC']),
    'sv_duskroom': pk.make_ramp(['#1C1834', '#40304E', '#785058', '#B8805C', '#EABE80', '#FFF0D0']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'sv_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'sv_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('sv_birchgold', 'sv_longgold', 'sv_duskroom', 'sv_limewall', 'sv_icemorning', 'sv_honeywood',)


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


UP = 12                               # the picture is painted on 76 rows; the clock version shows the upper 64, the art version the lower 64
H = N + UP
YY, XX = np.mgrid[0:H, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((H, N), -1.0)
        self.name = np.full((H, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (H, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < H:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((H, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < H:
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


WALL, SKYGOLD, WOOL, WOOD = 'sv_duskroom', 'sv_longgold', 'sv_boatblue', 'sv_honeywood'
FLOOR = 55


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def mix(dark, light, g):
    return dark + (light - dark) * g


# ---- the story, pose by pose
#      how much day is in the room
DAY = {0: 0, 5: .12, 6: .35, 7: .6, 8: .82, 9: 1, 17: .85, 18: .68, 19: .52, 20: .38, 21: .26, 22: .16, 23: .08, 24: 0}
#      the loose corner of the blanket
LOOSE = {0: (50, 33), 5: (49, 37), 6: (46, 42.5), 7: (41, 46.5), 8: (38, 47), 9: (39, 47), 13: (41, 43.5), 14: (43, 38.5), 15: (45, 37.5), 16: (47, 36.5), 17: (49, 35), 18: (50, 33)}
#      the father: pose, the column of his shoulders
HIS = {0: ('sit', 60), 10: ('rise', 59), 11: ('lay', 55), 12: ('pass', 51), 13: ('reach', 48), 14: ('take', 50), 15: ('take', 52), 16: ('take', 54), 17: ('take', 56), 18: ('pin', 56), 20: ('smooth', 57), 23: ('rise', 59), 24: ('sit', 60)}
HISLOOK = {0: 'down', 5: 'up', 7: 'level', 17: 'up', 23: 'level', 24: 'down'}
CHILD = {0: 'up', 7: 'beam', 18: 'up'}
HOP = {0: 0, 8: 1, 9: 0, 10: 1, 11: 0}
ARMS = {0: 'hug', 8: 'wide', 15: 'in', 16: 'hug'}      # round the bear, spread wide, or on their way back to it
#      moth holes in the wool: column and row in the blanket, how many pixels
HOLES = [(4, 4, 1), (9, 3, 1), (7, 9, 2), (2, 7, 1), (11, 14, 1), (14, 7, 1), (17, 11, 1), (19, 3, 3), (22, 8, 1), (25, 5, 1), (24, 13, 1)]
TWINKLE = {1: 2, 9: 3, 5: 29, 6: 0}


# ---- the room
def room(T, art, g):
    low = np.interp(YY, (27, 33), (0, 1))
    if art:      # up here the day comes back from the floor
        s = mix(2.3, 3.15, g) + mix(0, 1.5, g) * np.interp(YY, (UP, 34), (1, 0))
    else:
        s = 2.5 + low * mix(-.1, .7, g)
    s = s - .35 * (XX % 6 == 1)
    halo = np.interp(np.maximum(np.abs(XX - 36) - 15, np.abs(YY - 42.5) - 9.5), (0, 5), (1, 0)) * (YY > 27)
    T.put(YY < FLOOR, WALL, whole(s + halo * mix(.35, .8, g), 4))
    T.put(YY == FLOOR - 1, WALL, whole(3.2 + g, 4))
    if art:
        ceiling(T, g)
    f = mix(1.9, 3.6, g) + .5 * ((YY - FLOOR) % 3 == 1) + .5 * (vn(XX * .4, YY * 3, 2, 3) - .5)
    lit = box(24, FLOOR, 63, H) & (np.abs(XX - 44 + (YY - FLOOR) * .4) < 9 + (YY - FLOOR) * .5)
    T.put(YY >= FLOOR, WOOD, whole(f + lit * 2.6 * g, 4))
    # a rag rug
    rug = box(31, 61, 61, 69) & ~(((XX == 31) | (XX == 61)) & (YY % 2 == 0))
    for i, (ramp, d, l) in enumerate((('sv_cloth_white', 3.6, 6.2), ('sv_cloth_teal', 2.8, 4.6), ('sv_cloth_white', 3.6, 6.2), ('sv_coral', 3.2, 5.2), ('sv_cloth_yellow', 3.4, 5.6))):
        T.put(rug & (((XX - 31) // 3) % 5 == i), ramp, whole(mix(d, l, g) + .5 * lit * g - .5 * (YY % 2), 2))


def ceiling(T, g):
    """The two slopes of the roof in pale boards, and a shelf with a boat, shells and two books."""
    e = 14 + np.abs(XX - 34) * .42
    T.put(YY < e, WOOD, whole(mix(2.5, 5.4, g) - .5 * (np.floor(YY - np.floor(e)) % 4 == 0), 4))
    T.put((YY >= e) & (YY < e + 1), WOOD, mix(1.2, 3, g))
    T.put(box(3, 32, 15, 32), WOOD, mix(3.4, 5.4, g))
    T.sprite(['a.b.', 'abb.', 'abbc', 'abbc'], 4, 31, {'a': ('sv_cloth_teal', mix(2.6, 4.4, g)), 'b': ('sv_coral', mix(2.8, 4.6, g)), 'c': ('sv_cloth_yellow', mix(3.2, 5.6, g))})
    T.sprite(['..w..', '..ww.', '..www', 'mmmmm', '.mmm.'], 9, 31, {'w': ('sv_limewall', mix(4.6, 8, g)), 'm': ('sv_boatblue', mix(1.8, 3.4, g))})


def window(T, g):
    pane = box(21, 34, 51, 52)
    T.put(box(20, 33, 52, 54), 'sv_limewall', mix(3.4, 5.6, g))
    T.put(pane, SKYGOLD, whole(np.interp(YY, (34, 46), (8.0, 9.4)), 4))
    T.put(pane & (YY > 46), SKYGOLD, 6.4 + .6 * (YY % 2))
    T.put(pane & (YY > 46) & (np.abs(XX - 40.5) < (YY - 45) * .6) & (YY % 2 == 1), SKYGOLD, 9.6)
    T.sprite(['.www.', 'wwwww', 'wwwww', '.www.'], 38, 45, {'w': (SKYGOLD, 10)})
    for x, y in ((43, 45), (44, 43), (46, 44), (47, 42), (48, 43)):
        T.put(box(x, y, x, 46), 'sv_birchgold', 1.6)
    T.put(box(45, 34, 45, 52), 'sv_limewall', mix(3.4, 5.6, g))
    T.put(box(19, 53, 53, 53), 'sv_limewall', mix(4.2, 7.4, g))


def blanket(T, q, g):
    """Wool on two nails and a third: the top edge is one length in every pose, and the cloth hangs eighteen rows down from it."""
    cx, cy = at_pose(LOOSE, q)
    span, d = 16.0, float(np.hypot(cx - 34, cy - 33))
    sag = np.sqrt(max(0, 3 / 8 * d * (span - d))) if d < span else 0
    dim = mix(.7, 1.1, g)
    ends = {}
    for x in range(22, int(cx) + 1):
        if x <= 34:
            top = 33 + int(round(3.6 * (1 - ((x - 28) / 6) ** 2)))
        else:
            t = (x - 34) / max(1, cx - 34)
            top = int(round(33 + (cy - 33) * t + (4 * sag * t * (1 - t) if cx - 34 > 8 else 0) + (d >= span - .01) * 14 * t * (1 - t)))
        ends[x] = top
        tight = x <= 34 or cx - 34 > .85 * span
        fold = .45 * np.sin(x * 1.05 + .6) if tight else .8 * (x % 2) - .2
        foot = min(57 if q < 18 else 52, int(round(33 + (cy - 33) * max(0, x - 34) / max(1, cx - 34))) + 18 + (np.sin(x * .42) > .35) * (x <= 30 or cy < 34))
        for y in range(top, foot + 1):
            T.dot(x, y, WOOL, dim + fold)
        T.dot(x, foot - 1, 'sv_icemorning', mix(2.6, 4.2, g) + .5 * fold)
    for i, (u, v, size) in enumerate(HOLES):      # open wherever the cloth hangs smooth before the window; lost in the folds
        x = 22 + u if u <= 12 else int(round(34 + (u - 12) * (cx - 34) / span))
        if x not in ends or (u > 12 and cx < 48):
            continue
        y = ends[x] + v
        for a, b in ((0, 0), (1, 0), (0, 1))[:size]:
            T.dot(x + a, y + b, SKYGOLD, 7.5 if 0 <= q - TWINKLE.get(i, 99) < 3 else mix(8.5, 7, g))
    for x in (22, 34, 50):      # the nails
        T.dot(x, 32, 'sv_steel', mix(5, 7, g))


# ---- people
def ink(skin, s, shirt, legs, g):
    return dict(s=(skin, s), n=(skin, s + .5), m=(skin, s - 2), l=(skin, s - 2), g=(skin, s + 1), r=(skin, s - 1.6), b=(skin, s - 1), e=('sv_hair', .2), h=('sv_hair', .7), H=('sv_hair', 2.0),
                c=shirt, d=(shirt[0], shirt[1] - 1), i=(shirt[0], shirt[1] + 1.2), t=legs, u=(legs[0], legs[1] - .9), k=('sv_cloth_white', mix(3.4, 6, g)), K=('sv_cloth_white', mix(2.4, 5, g)))


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / max(1e-9, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def hand(T, W, c, far=False):
    x, y = int(round(c[0] - .5)), int(round(c[1] - .5))
    T.put(box(x, y, x + 1, y + 1), W['s'][0], W['s'][1] + (.6 if not far else -.4))


def arm(T, W, a, c, bone, side, far=False, r=.95):
    """Two bones of one length from shoulder a to hand c, in a long sleeve."""
    b = elbow(a, c, bone, side)
    sleeve = W['d' if far else 'i']
    T.put(along(b, c, r - .1), *sleeve)
    T.put(along(a, b, r), *sleeve)
    hand(T, W, c, far)


BONE = 4.8
FACE = {'level': ['..hhhh.', '.hhhhhh', '.sssshh', 'nseslsh', '.sslssb', '.llssbb', '..sbbb.', '...sss.'],
        'up': ['...hhh.', '.sshhhh', 'nsesshh', '.ssslsh', '.sslssb', '.llssbb', '..sbbb.', '...sss.'],
        'down': ['..hhhh.', '.hhhhhh', '.hssshh', '.seslsh', 'nsslssb', '.llssbb', '..sbbb.', '...sss.']}
SHIRT = ['..cccc.', '.cccccc', '.cccccd', '.cccccd', '.cccccd', '.cccccd', '.cccccd', '.cccccd', '.ccccdd']
LEGS = {'stand': ['.ttttu', '.tttuu', '.tt.uu', '.tt.uu', '.tt.uu', '.tt.uu', '.tt.uu', 'kkkKK.'],
        'step': ['..tttu.', '..ttuu.', '..ttuu.', '.tt.uu.', '.tt..uu', 'tt...uu', 'tt...uu', 'kkk.KKK'],
        'toes': ['.ttttu', '.tttuu', '.tt.uu', '.tt.uu', '.tt.uu', '.tt.uu', '.tt.uu', '.kk.KK', 'kk.KK.']}
SIT = ['..uutttttttttt', '..uutttttttttt', '..uutt........', '..uutt........', '..uutt........', 'KKKkkk........']
RISE = ['..tttttt..', '..uttttt..', '..uttt....', '.uutt.....', '.uutt.....', '.uutt.....', '.kkkkk....']


#      the father's picture book, open: cream pages, a dark spine, a boat with a red sail, a teal cover; and as it lies on the stool
BOOK = ['cpppp|ppppc', 'cprpp|ppppc', 'cprrp|ppppc', 'cprrr|ppppc', 'caaaa|ppppc', 'cpppp|ppppc', 'ccccc|ccccc']
LYING = ['.ppp.ppp.', 'cccc|cccc']


def pages(g):
    return {'p': ('sv_cloth_white', mix(5.6, 8, g)), '|': ('sv_boatblue', .4), 'a': ('sv_boatblue', mix(3.4, 4.8, g)), 'r': ('sv_coral', mix(3.6, 4.6, g)), 'c': ('sv_cloth_teal', mix(2.4, 3.8, g))}


def stool(T, q, g):
    T.put(box(55, 55, 63, 55), WOOD, mix(4.6, 6.8, g))
    for x in (56, 62):
        T.put(box(x, 56, x, 58), WOOD, mix(3.2, 5, g))
    if at_pose(HIS, q)[0] not in ('sit', 'rise'):
        T.sprite(LYING, 55, 54, pages(g))


def father(T, q, g):
    how, x = at_pose(HIS, q)
    look = at_pose(HISLOOK, q)
    W = ink('sv_skincoffee', mix(4.5, 5.2, g), ('sv_paint_green', mix(3.4, 4.6, g)), ('sv_denim', mix(3, 4.4, g)), g)
    W.update(l=(W['s'][0], W['s'][1] - 1.2), b=(W['s'][0], W['s'][1] - .5))      # a closed smile and a close-cut beard
    foot = 58
    if how in ('sit', 'rise'):      # both hands at the lower corners of the book, before his chest
        y = foot - (6 if how == 'sit' else 7)
        left, right = (x - 11.1, y - 3.1), (x - 2.1, y - 3.1)
        arm(T, W, (x - 3, y - 6), left, BONE, -1, far=True)
        T.sprite(SHIRT, x - 4, y, W)
        T.sprite(SIT if how == 'sit' else RISE, x - (11 if how == 'sit' else 7), foot, W)
        T.sprite(FACE[look], x - 5, y - 9, W)
        arm(T, W, (x + .4, y - 6), right, BONE, -1)
        T.sprite(BOOK, x - 12, y - 3, pages(g))
        hand(T, W, left, True)
        hand(T, W, right)
        return
    up = int(how == 'pin')      # on his toes for the nail
    y = foot - 14.5 - up
    cx, cy = at_pose(LOOSE, q)
    hold = how in ('take', 'pin', 'smooth')
    T.sprite(LEGS['toes' if up else 'step' if how == 'lay' or q in (13, 15, 17) else 'stand'], x - 4, foot, W)
    T.sprite(SHIRT, x - 4, foot - 8 - up, W)
    T.sprite(FACE[look], x - 5 + 2 * up, foot - 17 - up, W)
    if hold:      # the other hand lower down on the edge of the cloth, the elbow bent before his chest
        arm(T, W, (x - 1.2, y + 1), (cx - .4, 47.6), BONE, -1, far=True)
    if hold or how == 'reach':
        arm(T, W, (x - 1.5, y), (cx - .4, 39 if how == 'smooth' else cy + 1.4), BONE, -1)
    elif how == 'lay':      # behind him, the book just laid down
        arm(T, W, (x, y), (x + 4.5, foot - 6.6), BONE, 1)
    else:      # hanging at his side
        arm(T, W, (x + .8, y), (x + 2.6, foot - 6.6), BONE, 1)


KID = {'up': ['.hhhhhh..', 'hhhhhhss.', 'hhhhhsesn', 'hhhhssss.', '.hhmslss.', '.hssssll.', '...ssss..', '...sss...'],
       'beam': ['..hhhh...', '.hhhhhss.', 'hhhhhses.', 'hhhhssgsn', '.hhsrssr.', '.hsssrrs.', '...ssss..', '...sss...']}


#      sitting upright, the legs under the cover
BODY = ['..cccc.', '.dccccc', '.dccccc', '.dccccc', '.dccccc', '.dccccc', '.dccccc', '.dccccc']
#      a cream-coloured soft bear, facing us
BEAR = ['ww...ww', 'wwwwwww', '.wewew.', '.wwwww.', '.wwnww.', '.vwwwv.', '.vwwwv.', '.ww.ww.']


def bed(T, q, g):
    """The bed with a pillow and the cover, under it the legs of the child, who sits upright with a soft bear in the arms."""
    wood = mix(3.0, 5.0, g)
    red, cream = ('sv_coral', mix(3.2, 5, g)), ('sv_cloth_white', mix(4.8, 7.4, g))
    T.put(box(0, 41, 1, 62), WOOD, wood)
    T.put(box(0, 41, 1, 41), WOOD, wood + 1)
    T.put(box(2, 53, 25, 58), *red)
    T.put(box(2, 53, 25, 53), 'sv_coral', red[1] + .7)
    T.put(box(2, 55, 25, 55), *cream)
    T.put(box(2, 57, 25, 57), 'sv_paint_green', mix(3.6, 5.4, g))
    teal = mix(2.8, 4.6, g)
    T.sprite(['.ppp..', 'ppppp.', 'pppppp', 'dddddd'], 2, 52, {'p': ('sv_cloth_teal', teal), 'd': ('sv_cloth_teal', teal - .8)})
    T.put(box(2, 59, 26, 60), WOOD, wood - .6)
    T.put(box(26, 48, 27, 62), WOOD, wood)
    T.put(box(26, 48, 27, 48), WOOD, wood + 1)
    # the child
    W = ink('sv_skinchestnut', mix(4.7, 5.3, g), ('sv_cloth_yellow', mix(4.6, 6.2, g)), ('sv_cloth_yellow', 3), g)
    hop, arms = at_pose(HOP, q), at_pose(ARMS, q)
    y = 52 - hop
    T.sprite(BODY, 8, 52, W)
    T.sprite(BODY, 8, y, W)
    T.sprite(KID[at_pose(CHILD, q)], 8, y - 8, W)
    top = ('sv_coral', red[1] + .7)      # the cover over the legs, and the feet
    T.put(box(12, 52, 25, 52), *top)
    T.put(box(22, 51, 24, 51), *top)
    fur = mix(6.6, 8.4, g)
    B = {'w': ('sv_cloth_white', fur), 'v': ('sv_cloth_white', fur - 1), 'e': ('sv_hair', .3), 'n': ('sv_hair', 1.6)}
    if arms == 'hug':
        T.sprite(BEAR, 14, 50, B)
        T.sprite(KID[at_pose(CHILD, q)], 8, y - 8, W)
        arm(T, W, (12.4, 47.2), (18.5, 48.4), 3.4, 1, r=.85)
        T.put(box(18, 49, 19, 49), *B['w'])
        T.dot(19, 49, *B['v'])
        return
    T.sprite(BEAR, 20, 52, B)      # it sits on the cover meanwhile
    near = 1.2 * (arms == 'in')
    for a, c, side, tip in ((13.2, 18 - near, 1, 19), (10.2, 5.4 + near, -1, 4)):      # wide and low, the elbows bent, the open hands a little below the shoulders
        arm(T, W, (a, y - 5.6), (c, y - 5.1), 3.4, side, r=.85)
        if not near:
            T.dot(tip, y - 6, *W['s'])


def scene(p, art):
    q = p
    g = at_pose(DAY, q)
    T = Tones()
    room(T, art, g)
    window(T, g)
    blanket(T, q, g)
    stool(T, q, g)
    father(T, q, g)
    bed(T, q, g)
    im = np.zeros((H, N, 3))
    T.lay(im)
    return im[UP:] if art else im[:N]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stars in a blanket')


if __name__ == '__main__':
    skies = {'the panelled wall': [(y, pk.shade(WALL, 2.45)) for y in (0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
