"""field-supper: one of the Kansas series, for 15 June 2028. Low sun on a half-cut wheat field; a cook opens supper on the tailgate of a pickup, the combine stops, and out of the wheat, one after another, far more people stand up than the field could hide. For a 64x64 LED panel.

The picture. A clear evening in the middle of June, violet above and gold along the horizon, the sun low on the left behind the wheat. A block of standing wheat with a straight cut edge fills the left half; to the right of it lies pale stubble in level rows. At the end of the cut a plain red combine with a square cab, a low header with the bats of the reel over it, a short ladder and two unlike wheels. In front stands an old blue pickup, tail toward the wheat, the tailgate down under a cloth of red and white checks, on it a dark pot whose lid is off and a pie with a dark filling. The cook is a woman of sixty with short grey hair and a coral shirt. The driver is a young woman with a black ponytail and a blue shirt. The guests: a man in a blue-grey hat with a grey beard, a girl with two black plaits and a yellow shirt, a man with a red beard, somebody with brown hair in orange, somebody with a cloud of black curls in violet, and a small child.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses), told from the last turn of the reel. The cook lifts the lid, and a thin wisp of steam stands over the pot; a single drop of it goes off toward the wheat. The reel stops, the driver climbs down the ladder with her back to us, turns at the bottom and walks over to stand behind the pickup. The cook cuts the pie and holds out one plate. A hat rises out of the wheat, waves, then the man under it comes out and takes the plate. Then, one at a time: two plaits, a red beard, brown hair, black curls, and at the very end the small child. Three come out onto the stubble, the others stand in the wheat to the chest. The cook counts on her raised hand; the driver holds the next pie ready over the side of the bed and sets it down when the one on the cloth is nearly gone, and then has another. The film opens on the full count, six guests out of an empty field.

How the loop closes. The plates are empty and put away, the last pie is set down whole, and the guests go back the way they came and sink into the ears one by one, the hat last of all, with a wave. The driver climbs up, the lid goes on, the reel turns. That the pot and the pie are always as full as before is the licence of the loop.

The face. The light text pair stands on the deep, even evening sky; nothing changes above row 28 between columns 10 and 54. In the art version the land lies six rows higher and the sky is brighter, with long thin clouds lit from below.

Facts, each from a page or report that was read. Kansas Wheat (the growers' association and the commission): harvest starts in the south central part of the state in early to mid-June, moves north and west, and is complete by mid-July; its page on field meals suggests serving out of the back of the vehicle. Kansas Historical Society, Wheat People: families often brought the food straight to the field, one person kept the combine running while the rest gathered round a car trunk or the tailgate of a pickup, and homemade bread and pie belonged to it. Here everybody stops, the driver too. K-State, Harvesting Wheat (MF-2026): the reel turns slightly faster than the combine moves and lays the heads gently onto the platform.

Sizes. About 8 px to the metre in front: 14 px for the grown-ups, 11 for the girl, 9 for the small child. K-State's variety tests of 2002 in the east of the state give average plant heights of 32 to 36 inches, 0.8 to 0.9 m; the front of the wheat is 7 px. A self-propelled combine of 1938 in The Henry Ford is 132 inches high and 288 long, 3.4 by 7.3 m; this one stands farther off and is 15 px by 30 with its reel, a little over half of that scale. A pickup of 1954 is given as 191 inches long and 74 wide, 4.9 by 1.9 m; of this one 29 px are in the picture, tailgate included. A nine-inch pie would be 2 px; it is 5, nearly three times life, so that it reads as a pie.

Where it departs from life. Nobody could crouch unseen in wheat that reaches to the hip, and certainly not six of them; that is the joke. The people in the wheat stand in it to the chest. Nobody is a real person, the field is none in particular, the machines carry no make, and there is no lettering.

Set here for the series: `person`, one figure for all ages with arms given as paths of a fixed number of pixels that share edges (seven, six for the girl, five for the small child), the build stops when one is not; `low`, the last row the wheat leaves free, so that everybody is covered row by row; `ears`, the row of wheat drawn before them.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'field-supper'
FRAMES, SPEED = 48, 200
META = {"title": "Supper Comes to the Field", "category": "creative",
        "description": "Kansas, a June evening. The combine stops, the pot is open, one plate goes up. A hat rises out of the wheat, then two plaits, then a red beard, and they keep coming. #kansas #wheat #harvest #supper #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_ripewheat': pk.make_ramp(['#5A3420', '#9A6426', '#D09430', '#E8BC54', '#F6DC92', '#FFF8DC']),
    'ks_mulberry': pk.make_ramp(['#180A28', '#3A1450', '#6A2A88', '#9A5CB8', '#CCA4DC', '#F6ECFA']),
    'ks_tractorred': pk.make_ramp(['#3C0E1C', '#7C1620', '#B82420', '#E04C30', '#F49A72', '#FFE6D0']),
    'ks_supperlight': pk.make_ramp(['#3C3460', '#74527A', '#B87868', '#E8A048', '#FCCB60', '#FFF2BC']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ks_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ks_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'ks_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('ks_supperlight',)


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
        self.oy, self.low = 0, 99                                       # rows the whole land is moved by; the last row that dot may paint

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        if y > self.low:
            return
        x, y = int(round(x)), int(round(y)) + self.oy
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


WHEAT, SKY = 'ks_ripewheat', 'ks_supperlight'
HORIZON = 30
CORNER = 27                                                               # the near corner of the standing wheat: column, and the rows of its ears and its foot
EARS, FOOT = 43, 49


def land(T, art):
    """Sky, sun, stubble, and the block of standing wheat with its straight cut edges."""
    Y = YY - T.oy
    T.put(YY >= 0, SKY, whole(np.interp(YY, (0, 12, 25, 31, 37), (0, .3, .7, 3.0, 5.4)) if not art else np.interp(YY, (0, 8, 16, 21, 25), (.2, 1.0, 2.6, 4.4, 6.4)), 4))
    d = np.hypot(XX + .5 - 6, Y + .5 - 28)
    base = np.where(T.step >= 0, T.step, 0)
    T.put((d < 10) & (Y < HORIZON), SKY, whole(np.maximum(base, 6.2 - .55 * d), 2))
    T.put((d < 4) & (Y < HORIZON), SKY, 9.2)
    if art:                                                                # long thin clouds, lit from below
        for x0, x1, y in ((30, 52, 5), (36, 63, 6), (0, 15, 9), (0, 22, 10), (18, 40, 14), (44, 60, 16)):
            m = (YY == y) & (XX >= x0) & (XX <= x1)
            T.put(m, SKY, whole(np.interp(y, (5, 16), (3.4, 5.4)) - .5 * (np.minimum(XX - x0, x1 - XX) < 3), 4))
    # stubble: level rows, paler and closer together with distance
    dep = np.clip((Y - HORIZON) / 33, 0, 1)
    row = np.floor(9.0 * np.log1p(np.maximum(Y - HORIZON, 0) * .55)).astype(int) % 2
    T.put(Y >= HORIZON, WHEAT, whole(np.interp(dep, (0, .2, 1), (5.4, 4.6, 4.0)) - .6 * row + .7 * (_hash(XX // 2, Y, 5) > .82), 2))
    T.put(Y == HORIZON, WHEAT, 6.6)
    # the top of the standing wheat, its front, and the side along the cut edge in shade
    top_x = CORNER + (EARS - Y) * 2.15
    foot_x = CORNER + (FOOT - Y) * 1.5
    top = (Y > HORIZON) & (Y < EARS) & (XX <= top_x)
    side = (Y > HORIZON) & ~top & (XX > CORNER) & (XX <= foot_x) & (Y <= FOOT)
    front = (Y >= EARS) & (Y <= FOOT) & (XX <= CORNER)
    far = np.interp(Y, (HORIZON, EARS), (6.8, 5.8))
    ears = _hash(XX, Y // 2 + (XX % 2) * 40, 9)
    T.put(top, WHEAT, whole(far + .8 * (ears > .68) - .8 * (ears < .22), 2))
    stalk = _hash(XX, 0 * XX, 3)
    T.put(front, WHEAT, whole(np.interp(Y, (EARS, EARS + 2, FOOT), (6.0, 4.4, 2.0)) + .9 * (stalk > .6) - .6 * (stalk < .25), 2))
    T.put(front & (Y == EARS + (stalk > .5)), WHEAT, 7.4)
    T.put(side, WHEAT, whole(2.6 + .5 * (stalk > .5) - .5 * (Y > FOOT - (XX - CORNER) / 1.5 - 1), 2))


RED, DENIM = 'ks_tractorred', 'ks_denim'
MACHINE = {'r': (RED, 4.2), 'R': (RED, 5.4), 'v': (RED, 2.6), 'W': ('ks_boatblue', 1.4), 'g': ('ks_boatblue', 5.4), 'S': ('ks_steel', 3.6)}
COMBINE = [
    '.......RRRRRRRRRRR...',
    '.......rrrrrrrrrrrvSS',
    '.RRRRRRrrrrrrrrrrSS..',
    '.rgWWr.rrrrrrrrrrr...',
    '.rWWWrrrrrrrrrrrrrr..',
    '.rWWWrrrvvvvvvvvrrr..',
    '.rrrrrrrrrrrrrrrrrr..',
    '.vvvvvvvvvvvvvvvvvv..',
]
WHEELS = (53.5, 37.5, 3.6, 1.5), (61.5, 38.5, 2.6, .8)
REEL = {0: 0, 1: 1, 2: 2, 30: 0, 31: 1}
#      the driver on the way down: in the cab, on the step, on the ladder, on the ground, behind the truck
DOWN = {0: 'cab', 2: (46, 36), 3: (46, 39), 4: (46, 42), 5: (46, 44), 6: (50, 52), 7: 'truck', 24: (50, 52), 25: (46, 44), 26: (46, 42), 27: (46, 39), 28: (46, 36), 29: 'cab'}
SMALL = {'h': ('ks_hair', .8), 'H': ('ks_hair', 1.8), 's': ('ks_skinwheat', 5.4), 'e': ('ks_hair', .4), 'c': ('ks_shirtblue', 4.4), 'S': ('ks_shirtblue', 3.2), 'q': ('ks_denim', 1.4), 'k': ('ks_hair', .6), 'n': ('ks_skinwheat', 4.6)}
#      nine rows on the ladder, seen from behind, a hand on each rail; eleven on the way across: size by distance, drawn by hand
CLIMB = {0: ['.hhh.', '.hhh.', 'schc.', '.chcs', '.ccc.', '.qqq.', '.q.q.', '.k.q.', '...k.'], 1: ['.hhh.', '.hhh.', '.chcs', 'schc.', '.ccc.', '.qqq.', '.q.q.', '.q.k.', '.k...']}
CROSS = {k: ['.hhh..', 'hhhhh.', 'sssssh', 'sesesh', '.sss.h', 'ScccS.', 'scccs.', 'scccs.', '.q.q..', *v] for k, v in {0: ['.q.q..', '.k.k..'], 1: ['.k.q..', '...k..']}.items()}


def reel(T, turn):
    """The header, a low trough at the foot of the wheat, and over it the upper half of the reel: a hub and short level bats that stand clear of each other."""
    cx, cy, r = 39, 37.5, 4.6
    for i in range(6):
        t = np.pi * (i + turn / 2 + .25) / 3
        if np.sin(t) > .05:
            for k in np.arange(1, r, .5):                                  # the arm, no more than a shade on the wheat
                T.dot(np.floor(cx + k * np.cos(t)), np.floor(cy - k * np.sin(t)), WHEAT, 2.4)
            x, y = np.floor(cx + r * np.cos(t)), np.floor(cy - r * np.sin(t))
            for k in (-1, 0, 1):
                T.dot(x + k, y, RED, 4.8)
    for x in (38, 39):
        T.dot(x, 37, RED, 1.2)
    for x in range(35, 45):
        T.dot(x, 38, RED, 4.2)
        T.dot(x, 39, RED, 1.6)


def combine(T, q):
    """The red combine at the edge of the wheat, header to the left, and its driver between cab and ground."""
    Y = YY - T.oy
    T.sprite(COMBINE, 43, 33, MACHINE)
    T.put((Y >= 34) & (Y <= 35) & (XX >= 43) & (XX <= 59), RED, 1.0)
    T.put((Y >= 36) & (Y <= 38) & (XX >= 42) & (XX <= 48), RED, 1.0)
    for x, y, a, b in WHEELS:
        d = np.hypot(XX + .5 - x, Y + .5 - y)
        T.put(d < a, 'ks_hair', .8)
        T.put(d < b, 'ks_steel', 4.6)
    reel(T, at_pose(REEL, q))
    for y in range(34, 42):                                                # the ladder: two rails, a rung in every second row
        for x in range(44, 49):
            if x in (44, 48) or y % 2:
                T.dot(x, y, 'ks_steel', 7 if x in (44, 48) else 5.4)
    at = at_pose(DOWN, q)
    if at == 'cab':
        for x, y, k in ((46, 29, 'h'), (47, 29, 'h'), (46, 30, 's'), (47, 30, 'h'), (46, 31, 'c'), (47, 31, 'c')):
            T.dot(x, y, *SMALL[k])
    elif at != 'truck':
        x, foot = at
        T.sprite((CLIMB if foot <= 44 else CROSS)[q % 2], x - 2, foot, SMALL)


CAR = {'u': ('ks_boatblue', 3.4), 'B': ('ks_boatblue', 4.8), 'v': ('ks_boatblue', 2.0), 'w': ('ks_hair', .8), 'T': ('ks_steel', 6.0), 'g': ('ks_boatblue', 7.0), 'G': ('ks_boatblue', .4), 'l': (RED, 4.6), 'S': ('ks_steel', 4.4)}
TRUCK = [
    '..........BBBBBBBB',
    '.........BuggGGGuG',
    '.........ugGGGGGuG',
    '.........uGGGGGGuG',
    'BBBBBBBBBuuuuuuuuu',
    'uuuuuuuuuuuuuuuuuu',
    'luuuuuuuuvuuuuuuuu',
    'luuwwwwwuvuuuuuuuu',
    'vuwwwwwwwvuuuuuuuu',
    'SSwwTTTwwvvvvvvvvv',
    '..wwTTTww.........',
    '..wwTTTww.........',
    '..wwwwwww.........',
    '...wwwww..........',
]
CLOTH = {'r': ('ks_coral', 2.4), 'w': ('ks_cloth_white', 6.4)}


def truck(T):
    """An old blue pickup, its tailgate down toward the wheat, a checked cloth over it."""
    Y = YY - T.oy
    T.put((XX >= 36) & (Y >= 59) & (Y <= 61), WHEAT, 1.8)
    T.sprite(TRUCK, 46, 61, CAR)
    for y in range(53, 57):
        for x in range(35, 46):
            if y == 56 and x % 4 > 1:
                continue
            c = 'rw'[(x // 2 + y // 2) % 2]
            T.dot(x, y, *CLOTH[c])


PIE = {'c': ('ks_honeywood', 7.0), 'C': ('ks_honeywood', 4.8), 'f': ('ks_mulberry', 2.6), 't': ('ks_steel', 4.0), 'T': ('ks_steel', 2.4)}
TABLE = 53
#      five wide: a rim of crust, a strip of crust on a slant over the dark filling, a tin; and what is left of it
FOOD = {'G': ('ks_honeywood', 3.6), 'D': ('ks_mulberry', 2.0)}
SHAPE = {'whole': ['.ccc.', 'cfCcc', 'cCcfc', '.ttT.'], 'held': ['.ccc.', 'cffCc', '.ttT.'], 'half': ['.c...', 'cfc..', 'cCctT', '.ttT.']}
#      the pie on the cloth, never more than one; and the poses in which the driver has the next one ready
PIES = {0: 'whole', 6: 'half', 15: 'whole', 18: 'half', 21: 'whole', 22: 'half', 24: 'whole'}
READY = {0: False, 12: True, 15: False, 18: True, 21: False, 22: True, 24: False}


def pie(T, x, row, state='whole'):
    T.sprite(SHAPE[state], x, row, PIE)


KETTLE = {'l': ('ks_steel', 8.4), 's': ('ks_steel', 7.0), 'D': (DENIM, 1.2), 'd': (DENIM, 2.4), 'b': (DENIM, 4.4), 'o': ('ks_coral', 3.4)}


def pot(T, q):
    """The big pot of dark enamel; its lid is on, or lies before it on the cloth."""
    T.sprite(['lool', 'dbdD', 'ddDD', '.DD.'], 36, 53, KETTLE)
    if q < 1 or q > 29:
        T.sprite(['.DD.', 'llls'], 36, 50, KETTLE)
    else:
        T.sprite(['llls'], 36, 55, KETTLE)


def steam(T, im, q):
    """A thin wisp over the open pot, one pixel wide; early on a single drop of it goes off toward the wheat."""
    if not 1 <= q <= 29:
        return
    n = q // 2 % 2
    wisp = [(37 + n, 48, .7), (38 - n, 47, .6), (37 + n, 46, .4)]
    wisp += {4: [(34, 44, .5)], 5: [(34, 44, .5)], 6: [(31, 43, .4)]}.get(q, [])
    for x, y, a in wisp:
        im[y + T.oy, x] = im[y + T.oy, x] * (1 - a) + np.array(rgb('#FFF3DC'), float) * a


# ---- the people
def skin(ramp, a, hair, h):
    return {'s': (ramp, a), 'z': (ramp, a + .5), 'n': (ramp, a - .6), 'e': ('ks_hair', .4), 'h': (hair, h), 'H': (hair, h + .8)}


FRONT = {'tail': ['.hHh.', 'hhhhh', 'sssss', 'seses', 'sssss', '.sss.'],
         'short': ['.hHh.', 'hhhhh', 'hsssh', 'seses', 'sssss', '.sss.'],
         'curls': ['.hHhHh.', 'hhhhhhh', 'hhsssHh', 'hsesesh', '.sssss.', '..sss..'],
         'beard': ['.hHh.', 'hhhhh', 'sssss', 'seses', 'sssss', 'sbbbs', '.bbb.'],
         'hat': ['..uuU..', '.vvvvv.', 'uuuuuUU', '.nnnnn.', '.seses.', '.sssss.', '.bbbbb.', '..bbb..'],
         'bob': ['..hHh..', '.hhhhh.', 'hhssshh', 'hsesesh', '.sssss.', '..sss..']}
SIDE = {'tail': ['.hHh.', 'hhhhh', 'hhsss', 'hsses', 'sssss', '.ssss'],
        'short': ['.hHh.', 'hhhhh', 'hhsss', 'hsses', 'sssss', '.ssss'],
        'curls': ['.hHhh.', 'hhhhhh', 'hhhsss', 'hhsses', '.sssss', '..ssss'],
        'beard': ['.hHh.', 'hhhhh', 'hssss', 'hsses', 'sssss', 'ssbbb', '..bbb'],
        'hat': ['..uuU..', '.vvvvv.', 'uuuuuUU', '.hnnnn.', '.hsses.', '.sssss.', '.sbbbb.', '...bbb.'],
        'bob': ['.hHh.', 'hhhhh', 'hhsss', 'hhses', 'hhsss', '.ssss']}
BACK = {5: ['.hHh.', 'hhhhh', 'hhhhh', 'hhhhh', '.hhh.', '.sss.'], 'hat': ['..uuU..', '.vvvvv.', 'uuuuuUU', '.hhhhh.', '.hhhhh.', '..hhh..', '..sss..']}

#      arms as the pixels of one path from the shoulder to the hand, outward from the trunk's edge and down from the shoulder row; seven for grown-ups, six for the girl, five for the small child
ARM = {'hang': '1,0 1,1 2,1 2,2 2,3 2,4 1,4', 'wave': '1,0 2,0 3,0 3,-1 4,-1 4,-2 5,-2',
       'plate': '1,0 1,1 1,2 1,3 1,4 2,4 2,3', 'hold': '1,0 1,1 2,1 3,1 3,2 3,3 2,3', 'count': '1,0 1,1 2,1 3,1 3,0 4,0 4,-1', 'count low': '1,0 1,1 1,2 2,2 3,2 3,1 4,1', 'low': '1,0 1,1 2,1 2,2 2,3 3,3 3,2', 'greet': '1,0 1,1 2,1 2,0 3,0 3,-1 3,-2',
       'girl hang': '1,0 1,1 2,1 2,2 2,3 1,3', 'girl wave': '1,0 2,0 3,0 3,-1 4,-1 4,-2', 'girl plate': '1,0 1,1 2,1 2,2 2,3 1,3',
       'tot greet': '1,0 2,0 3,0 3,-1 3,-2',
       'lid': '1,0 1,1 2,1 3,1 3,0 3,-1 4,-1', 'lid up': '1,0 2,0 3,0 3,-1 4,-1 4,-2 5,-2'}
ARM = {k: [tuple(map(int, q.split(','))) for q in v.split()] for k, v in ARM.items()}
SIZE = {'girl': 6, 'tot': 5}
for how, path in ARM.items():
    if len(path) != SIZE.get(how.split()[0], 7) or any(abs(a - c) + abs(b - d) != 1 for (a, b), (c, d) in zip(path, path[1:])):
        raise ValueError(f'arm {how}: {len(path)} pixels, or not joined edge to edge')

LEGS = {'stand': ['q.Q', 'q.Q', 'q.Q', 'k.K'], 'pace': ['q.Q', 'q.Q', 'k.Q', '..K'], 'pace2': ['q.Q', 'q.Q', 'q.K', 'k..']}
WHO = {
    'cook': dict(skin('ks_skinolive', 4.8, 'ks_hair', 8.8), hair='short', c=('ks_coral', 4.8), S=('ks_coral', 3.6), q=(DENIM, 2.4), k=('ks_hair', 1.6)),
    'driver': dict(skin('ks_skinwheat', 5.4, 'ks_hair', .8), hair='tail', tail=1, c=('ks_shirtblue', 4.0), S=('ks_shirtblue', 3.0), q=(DENIM, 1.6), k=('ks_hair', 1.0)),
    'hat': dict(skin('ks_skinumber', 6.0, 'ks_hair', 8.6), hair='hat', u=(DENIM, 5.4), U=(DENIM, 4.2), v=(DENIM, 1.6), b=('ks_hair', 8.6), c=('ks_cloth_teal', 4.6), S=('ks_cloth_teal', 3.4), q=(DENIM, 2.0), k=('ks_hair', 1.4)),
    'girl': dict(skin('ks_skinchestnut', 5.2, 'ks_hair', .8), hair='short', plaits=1, c=('ks_cloth_yellow', 8.2), S=('ks_cloth_yellow', 6.6), q=('ks_mulberry', 4), k=('ks_hair', 1.4), small='girl'),
    'beard': dict(skin('ks_skinlight', 5.4, 'ks_ginger', 3.8), hair='beard', b=('ks_ginger', 4.2), c=('ks_paint_green', 4.4), S=('ks_paint_green', 3.2), q=('ks_dog', 2.2), k=('ks_hair', 1.2)),
    'tot': dict(skin('ks_skincoffee', 5.0, 'ks_hair', .6), hair='short', c=('ks_boatblue', 5), S=('ks_boatblue', 4), q=('ks_boatblue', 2), k=('ks_cloth_white', 7), small='tot'),
    'curls': dict(skin('ks_skincoffee', 5.0, 'ks_hair', .8), hair='curls', c=('ks_mulberry', 5.4), S=('ks_mulberry', 4.2), q=(DENIM, 2), k=('ks_hair', 1)),
    'bob': dict(skin('ks_skinolive', 5.4, 'ks_dog', 2.0), hair='bob', c=('ks_tangerine', 4.4), S=('ks_tangerine', 3.4), q=(DENIM, 2), k=('ks_hair', 1)),
}


def ears(T, x, low, w):
    """The wheat a person stands in: the ears of the row before them, uneven, always the same ones."""
    for i in range(int(x) - w, int(x) + w + 1):
        h = _hash(i, low, 21)
        if (i + low) % 3 == 0:
            T.dot(i, low, WHEAT, 7.2 if h > .5 else 5.6)
        T.dot(i, low + 1, WHEAT, 6.6 if h > .5 else 5.0)


def person(T, who, x, foot, view='front', legs='stand', left='hang', right='hang', low=99):
    """One person of 14 rows (the girl 11, the small child 9): middle column x, soles on row foot; low: the last row the wheat leaves free."""
    L = WHO[who]
    small = L.get('small', '')
    cut, T.low = T.low, low
    under = LEGS[legs][{'girl': 1, 'tot': 2}.get(small, 0):]
    for j, row in enumerate(under):
        for i, ch in enumerate(row):
            if ch != '.':
                r, s = L[ch.lower()]
                T.dot(x - 1 + i, foot + 1 - len(under) + j, r, s - ch.isupper() * .8)
    tall = {'girl': 3, 'tot': 2}.get(small, 4)
    s = foot + 1 - len(under) - tall
    for j in range(tall):
        for i in range(-1, 2):
            T.dot(x + i, s + j, *L['c' if i < 1 else 'S'])
    rows = (SIDE if view in ('left', 'right') else FRONT)[L['hair']]
    if small == 'tot':
        rows = ['.hHh.', *rows[2:]]
    if view == 'back':                                                     # going home: hair where the face was, and the neck
        rows = BACK.get(L['hair'], BACK[5])
    d = {'right': 1, 'left': -1}.get(view, 0)
    w = len(rows[0])
    T.sprite(rows, x - w // 2 if d >= 0 else x - (w - 1) // 2, s - 1 + ('b' in L and view != 'back'), L, flip=d < 0)
    if d:
        T.dot(x + 3 * d, s - 2, *L['s'])
    if 'plaits' in L and view == 'back':
        for i, j in ((-1, 0), (1, 0), (-1, 1), (1, 1)):
            T.dot(x + i, s + j, *(('ks_coral', 4.6) if j else L['h']))
    elif 'plaits' in L:
        for e in (-1, 1) if not d else (-d,):
            for i, j in ((3, -3), (3, -2), (4, -2), (4, -1)):
                T.dot(x + e * i, s + j, *L['h'])
            T.dot(x + e * 4, s, 'ks_coral', 4.6)
    if 'tail' in L:
        for j in (-4, -3, -2, -1):
            T.dot(x - 3 * (d or 1), s + j, *L['h'])
    out = []
    for how, e in ((left, -1), (right, 1)):
        path = ARM[f'{small} {how}' if small else how] if how else ()
        for i, (a, b) in enumerate(path):
            T.dot(x + e * (1 + a), s + b, *L['z' if i == len(path) - 1 else 'S' if i < 2 else 's'])
        if path:
            hx, hy = x + e * (1 + a), s + b
            T.dot(hx + (e if how in ('wave', 'greet', 'hold') or how == 'plate' and small else 0), hy + (how == 'hang'), *L['z'])
            out.append((hx, hy))
            if how == 'plate':                                             # supper on a plate, close to the shirt, the hand under its middle
                n = x + e * (2 if who == 'cook' else 1)
                T.dot(x + e * 2, hy, *L['z'])
                if who == 'cook':                                          # hers is held out one pixel farther
                    T.dot(x + e * 4, hy, *L['z'])
                for i in range(4):
                    T.dot(n + e * i, hy - 1, 'ks_hair', 8.9 - .5 * (i in (0, 3)))
                T.dot(n + e, hy - 2, *FOOD['G'])
                T.dot(n + e * 2, hy - 2, *FOOD['D'])
            if how.startswith('count'):                                    # one finger up
                T.dot(hx, hy - 1, *L['z'])
    T.low = cut
    if low < 99:
        ears(T, x, low, 3)
    return out


def shadow(T, x, foot):
    """The low sun is behind us on the left: a level shadow runs off to the right."""
    for i in range(1, 7):
        T.dot(x + i, foot, WHEAT, 2.4)
    T.dot(x + 5, foot + 1, WHEAT, 2.8)


# ---- the story, pose by pose (32 poses), counted from the last round of the reel; the loop opens at pose OPEN, with everybody up
OPEN = 22
LOW = {'bob': 38, 'curls': 38, 'tot': 38}                                  # the last row the ears leave free of somebody farther back; 42 in front
#      in the wheat: (row of the soles, left arm, right arm); on the stubble: (column, row, view, legs, left, right)
WAY = {
    'hat': (17, {0: None, 7: (53, 0, 0), 8: (47, 0, 'wave'), 10: (17, 51, 'front', 'pace', 'hang', 'hang'), 11: (17, 55, 'right', 'stand', 'hang', 'plate'), 24: (17, 55, 'right', 'stand', 'hang', 'hang'),
                 29: (17, 51, 'back', 'pace', 'hang', 'hang'), 30: (47, 0, 'wave'), 31: (53, 0, 0)}),
    'girl': (7, {0: None, 11: (51, 0, 0), 12: (47, 'wave', 0), 13: (7, 51, 'front', 'pace', 'hang', 'hang'), 14: (7, 55, 'front', 'pace2', 'hang', 'hang'), 15: (7, 59, 'front', 'pace', 'hang', 'hang'), 16: (10, 62, 'right', 'stand', 'hang', 'hang'),
                 18: (10, 62, 'right', 'stand', 'hang', 'plate'), 24: (10, 62, 'right', 'stand', 'hang', 'hang'), 25: (7, 59, 'back', 'pace', 'hang', 'hang'), 26: (7, 55, 'back', 'pace2', 'hang', 'hang'), 27: (7, 51, 'back', 'pace', 'hang', 'hang'),
                 28: (47, 'wave', 0), 29: (51, 0, 0), 30: None}),
    'beard': (3, {0: None, 14: (53, 0, 0), 15: (47, 0, 'greet'), 17: (3, 51, 'front', 'pace', 'hang', 'hang'), 18: (3, 55, 'right', 'stand', 'hang', 'hang'), 20: (3, 55, 'right', 'stand', 'hang', 'plate'),
                  24: (3, 51, 'back', 'pace', 'hang', 'hang'), 25: (47, 0, 'greet'), 26: (53, 0, 0), 27: None}),
    'bob': (9, {0: None, 17: (50, 0, 0), 18: (44, 'wave', 0), 24: (50, 0, 0), 25: None}),
    'curls': (17, {0: None, 19: (50, 0, 0), 20: (44, 0, 'greet'), 26: (50, 0, 0), 27: None}),
    'tot': (27, {0: None, 21: (45, 0, 0), 22: (40, 0, 'greet'), 24: (45, 0, 0), 25: None}),
}


#      the cook: where she looks, and her two arms
COOK = {0: ('right', 'hang', 'lid'), 1: ('right', 'hang', 'lid up'), 2: ('right', 'hang', 'hang'), 6: ('left', 'plate', 'hang'), 11: ('left', 'hang', 'hang'),
        **{q: ('front' if q > 21 else 'left', 'count low' if q % 2 else 'count', 'hang') for q in range(12, 23)}, 23: ('front', 'count', 'hang'), 24: ('left', 'hang', 'hang'), 27: ('right', 'hang', 'hang'), 30: ('right', 'hang', 'lid')}


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    T.oy = -6 if art else 0
    land(T, art)
    combine(T, q)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(T, im, q)                                                        # behind everybody
    oy = T.oy
    T = Tones()
    T.oy = oy
    now = {who: (x, at_pose(t, q)) for who, (x, t) in WAY.items()}
    for who, (x, st) in now.items():
        if st and len(st) == 3:
            person(T, who, x, st[0], low=LOW.get(who, 42), left=st[1], right=st[2])
    ready = at_pose(READY, q)
    if at_pose(DOWN, q) == 'truck':
        person(T, 'driver', 50, 55, 'front' if ready else 'left', left='hold' if ready else 'low' if q in (15, 21) else 'hang', right='hold' if ready else 'hang')
    truck(T)
    if ready:
        pie(T, 48, 52, 'held')                                                     # held out over the side of the bed
    pot(T, q)
    pie(T, 41, TABLE, at_pose(PIES, q))
    for who, (x, st) in sorted(now.items(), key=lambda a: a[1][1][1] if a[1][1] and len(a[1][1]) == 6 else 0):       # who stands nearer comes later
        if st and len(st) == 6:
            shadow(T, st[0], st[1])
            person(T, who, *st)
    look, left, right = at_pose(COOK, q)
    shadow(T, 31, 60)
    person(T, 'cook', 31, 60, look, left=left, right=right)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'field supper')


if __name__ == '__main__':
    skies = {'the evening sky': [(y, pk.shade(SKY, s)) for y, s in ((0, 0), (12, .3), (24, .7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
