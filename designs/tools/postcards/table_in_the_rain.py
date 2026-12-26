"""table-in-the-rain: one of the Sweden series, held for 22 June 2029, Midsummer Eve.

A long white table stands under the birches, laid with new potatoes and dill, strawberries, a jug of
juice and herring on a blue plate. The first big drops fall. Everybody looks up, nobody runs. Hands go
to the edge and the table rises, dishes and all: three carry it from behind, one more has its far end.
Behind it two take a kitchen chair by the seat, left and right, and on it the oldest guest, a wreath in
her white hair, goes on eating. They walk to the red barn, where lamps are lit in the wide open door. The
front of the party is just in the light when the rain stops. They look up, they laugh, and they carry it
all back to where it stood. She has not put down her fork. The next shower is on its way, and so the loop
closes.

The loop opens in the walk, with the party nearly at the door. Everybody goes one column a pose, six
columns there and six back, the chair one pose behind the table on the way there and one ahead of it on
the way back; so nobody is ever cut by the edge of the picture. That is one double step: a planted foot
keeps its pixel for four poses while the body passes over it, then swings for two. Every arm keeps its
length in all poses: `path` and `bent` stop the build when a hand is out of reach. Nobody turns round,
so two always walk backwards, as people do who carry a table.

Against a solemn reading: the legs of the table and of all who carry it are always in sight, its hem is
two rows short, the hands that lift are two by two pixels, the dishes are high and coloured, and
everybody smiles, also at the sky. The one who is carried sits upright, eats, smiles between bites, and
is the only one who never looks up.

The face stands on the dark top of the shower cloud; nothing moves in columns 10 to 54 above row 28, so
its rain begins at row 29. The art version stands five rows higher and lets the rain fall from the top.

Sizes: a grown-up of 20 rows for about 1.75 m gives some 11 pixels a metre. The table top is 9 rows over
the grass at rest and the seat 4 to 5: the maker Nola gives 75 cm and 45 cm for its long table. Its 25
columns are 2.2 m, room for three side by side at the 60 cm a person that IKEA's guide asks for. The barn
door is 23 rows, 2 m. The birches run out of the picture: silver birch grows to 15 m (Forestry England)
or 25 m (Royal Horticultural Society). What stands on the table follows Visit Sweden: herring, new
potatoes with dill, strawberries, and flower crowns worn through the day. Showers are common on Midsummer
Eve, says SMHI, the Swedish weather service. The paint of the barn has its red from the copper mine at
Falun; in the nineteenth century farmers began to paint homes and barns with it on a larger scale (the
maker's own history, Falu Rödfärg).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'table-in-the-rain'
FRAMES, SPEED = 48, 200
META = {"title": "Everybody Lift", "category": "cartoon",
        "description": "Midsummer Eve in Sweden: a long white table under the birches, with new potatoes, dill and strawberries. The first big drops fall and nobody runs. Hands to the edge, up it goes, dishes and all, and off to the barn. Two more bring the oldest guest on her chair, and she goes on eating. Then the sun comes out. "
                       "#sweden #midsummer #table #rain #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_birchbark': pk.make_ramp(['#2A262C', '#6A646A', '#A8A4A6', '#D6D4D2', '#F0EEEA', '#FFFEFA']),
    'sv_duskroom': pk.make_ramp(['#1C1834', '#40304E', '#785058', '#B8805C', '#EABE80', '#FFF0D0']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'sv_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'sv_tractorred': pk.make_ramp(['#3C0E1C', '#7C1620', '#B82420', '#E04C30', '#F49A72', '#FFE6D0']),
    'sv_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'sv_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'sv_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'sv_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'sv_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'sv_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'sv_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'sv_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'sv_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'sv_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'sv_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('sv_duskroom', 'sv_junecrown', 'sv_limewall', 'sv_rainlight', 'sv_icemorning', 'sv_slate',)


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
        self.dy = 0      # rows by which sprites and dots stand lower (higher when negative)

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y)) + self.dy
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
                    if 0 <= x < N and 0 <= y + self.dy < N:
                        on[y + self.dy, x] = True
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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY, GRASS, LEAF, BARK, RED, GOLD, CLOTH, WOOD = 'sv_rainlight', 'sv_shortgrass', 'sv_junecrown', 'sv_birchbark', 'sv_tractorred', 'sv_duskroom', 'sv_cloth_white', 'sv_honeywood'
UP = -5      # rows the art version stands higher
OPEN = 17    # the loop opens with the front of the party at the barn

#      the story, pose by pose, counted from the sunny table
HOME, REACH = (25, 1), 6          # the table's left end and the chair group's, and how far everybody walks
TABLE_GO, CHAIR_GO = (12, 22), (13, 21)      # the first step there, the first step back
TABLE_UP = {0: 0, 9: 1, 10: 2, 29: 1, 30: 0}
CHAIR_UP = {0: 0, 10: 1, 11: 3, 28: 1, 29: 0}
SUN = {0: 1, 4: .5, 5: 0, 19: .5, 20: 1}
RAIN = {0: 0, 4: 3, 5: 8, 6: 99, 18: 8, 19: 0}
LOOKS = {0: 'laugh', 2: '', 5: 'up', 7: '', 19: 'up', 21: 'laugh', 24: ''}
EATS = {0: 'plate', 4: 'fork', 6: 'plate', 11: 'fork', 13: 'plate', 18: 'fork', 20: 'plate', 25: 'fork', 27: 'plate'}


def gone(go, q):
    """Columns walked at pose q, one a pose: there, a stop under the barn's lamps, and back."""
    a, b = go
    return min(REACH, max(0, q - a + 1)) - min(REACH, max(0, q - b + 1))


def step(go, q):
    """Which sixth of a double step the legs are in, and which way they go. A walk of six columns ends on the feet it began on."""
    there, back = go
    return ((q - back + 4) % 6, -1) if back <= q < back + REACH else (gone(go, q) % 6, 1)


def backdrop(T, q, art):
    d, sun = UP * art, at_pose(SUN, q)
    y = YY - d
    low = np.interp(y, (0, 12, 25, 31, 37, 41), (2.4, 3, 3.6, 4.2, 4.8, 5.2) if art else (.2, .5, .8, 2.6, 4.4, 5.2))
    T.put(YY < 64, SKY, whole(low + sun * np.interp(y, (28, 34), (1.1 * art, 2.2)), 4))
    hill = 36 + d + 1.6 * np.sin(XX * .42 + 1) + 1.1 * np.sin(XX * .95)
    T.put((YY >= hill) & (y < 44), SKY, 3.6 + sun)
    g = 3.8 + .9 * (vn(XX, YY * 1.8, 3.2, 21) - .5) - .8 * np.interp(y, (42, 63), (-1, 1)) + 0.8 * sun
    T.put(y >= 42, GRASS, whole(g, 1))


def birch(T, art, cx, foot, w, marks):
    d = UP * art
    x = cx + .7 * np.sin((YY - foot - d) * .1)
    on = (np.abs(XX - x) <= w) & (YY < foot + d)
    T.put(on, BARK, np.where(XX < x - .3, 7.6, 5.8))
    for y, a in marks:
        T.put(on & (YY == y + d) & ((XX > x) == bool(a)), BARK, 1.4)


def leaves(T, art):
    for cx, cy, rx, ry in ((2, 3, 9, 7), (10, 2, 7, 5), (1, 13, 5, 6)) + (((22, 0, 9, 5), (14, 8, 5, 4)) if art else ()):
        r = np.hypot((XX - cx) / rx, (YY - cy) / ry) + .8 * (vn(XX, YY, 1.6, cx) - .5)
        T.put(r < 1, LEAF, whole(4.6 - 1.6 * (YY - cy) / ry + 2 * (vn(XX, YY, 1.5, cy) - .5), 1))


BARN, DOOR = 44, 50


def barn(T, art):
    d = UP * art
    e = 28 + d - (XX - BARN) * .8
    y = YY - d
    on = (XX >= BARN) & (YY > e) & (y < 55)
    T.put(on, RED, whole(3.6 - .7 * (XX % 4 == 2) + .3 * (y > 40), 2))
    T.put((XX >= BARN - 2) & (YY > e - 3) & (YY <= e - 1), 'sv_slate', 3)
    T.put((XX >= BARN - 2) & (YY > e - 1) & (YY <= e), 'sv_limewall', 7)
    T.put((XX == BARN) & on, 'sv_limewall', 7)
    inside = (XX >= DOOR) & (y >= 32) & (y < 55)
    T.put((XX >= DOOR - 1) & (y >= 31) & (y < 55), 'sv_limewall', 7.4)
    glow = 9 - np.hypot(XX - 57.5, (y - 39.5) * np.where(y > 39, 1.1, .8)) * .44      # its middle between pixels, or it draws a plus
    T.put(inside, GOLD, whole(np.maximum(glow, 3.4), 2))
    T.put(inside & (y >= 51), GOLD, whole(4.2 + .5 * (y == 51) - .3 * np.abs(XX - 58), 2))      # the floor
    T.put(inside & (y == 32), GOLD, 2.8)      # the thickness of the wall
    T.put(inside & (XX == DOOR), RED, 2.4)
    for i, (x, w) in enumerate(((53, 34), (56, 35), (59, 35), (62, 34))):      # lamps on a wire
        T.put((XX == x) & (y == w), GOLD, 10)
        T.put((XX >= x - 1) & (XX <= x + 1) & (y == w - 1), GOLD, 3.4)
    T.lift((y >= 55) & (XX >= DOOR - (y - 55) * .8), 1)      # their light on the grass


def rain(T, q, art):
    """A few slanting strokes of four rows behind everybody, five rows further down at each pose."""
    n, d = at_pose(RAIN, q), UP * art
    top = -4 if art else 28
    h = 60 + d - top
    for i in range(min(n, 24 if art else 16)):
        t = (i * 23 + 5 * q) % (h // 5 * 5 + 5)
        x = (i * 11 + 4 + (i * 23 + 5 * q) // (h // 5 * 5 + 5) * 7 - t // 3) % 64
        for j in range(4):
            c, y = x - j // 2, top + t + j
            if (y > 28 or art) and 0 <= y < 60 + d and 0 <= c < 64 and T.names[T.name[y, c]] in (SKY, GRASS):
                T.step[y, c] += 1.9 if T.names[T.name[y, c]] == SKY else 1.2


SKIN = {'fair': ('sv_skinlight', 5.4), 'olive': ('sv_skinolive', 5), 'wheat': ('sv_skinwheat', 5.6), 'chestnut': ('sv_skinchestnut', 5), 'coffee': ('sv_skincoffee', 4.7)}


def look(skin, hair, shirt, trousers=('sv_denim', 4)):
    s = SKIN[skin]
    return {'s': s, 'm': (s[0], s[1] - 1.8), 'M': (s[0], s[1] - 3), 'l': (s[0], s[1] + 2), 'r': ('sv_wallpink', 6.8), 'e': ('sv_hair', .4), 'h': hair, 'H': (hair[0], hair[1] - 1), 'j': shirt, 'J': (shirt[0], shirt[1] - 1.2), 'D': (shirt[0], shirt[1] - 2.4),
            't': trousers, 'T': (trousers[0], trousers[1] - 1.2), 'k': ('sv_hair', 3), 'K': ('sv_hair', 2), 'g': (LEAF, 5), 'w': (CLOTH, 8), 'y': ('sv_cloth_yellow', 7)}


#      three-quarter heads of eight rows that look to the right: hair, a brow, the eyes, a row of cheek, the smile with
#      its corners up, the chin. Looking up is the eyes a row higher; the smile stays
HAIR = {'short': ['..hhhh.', '.hhhhhh', '.hh', '.h', '.h', '..', '..', '..'],
        'long': ['..hhhh.', '.hhhhhh', 'hhh', 'hh', 'hh', 'hh', 'hh', 'hh'],
        'bun': ['..hhhh.', '.gwgygw', 'HHh', 'HH', '.h', '..', '..', '..'],
        'wreath': ['..hhhh.', '.gwgygw', 'hhh', 'hh', 'hh', 'hh', 'hh', 'hh']}
FACE = {'': ['', '', 'ssss', 'sesse', 'sssss', 'smssm', 'ssmms', 'ssss.'],
        'up': ['', '', 'esse', 'sssss', 'sssss', 'smssm', 'ssmms', 'ssss.'],
        'laugh': ['', '', 'ssss', 'sesse', 'sssss', 'smllm', 'ssmms', 'ssss.'],
        'oldest': ['', '', 'ssss', 'sesse', 'srssr', 'smssm', 'ssmms', 'ssss.'],
        'open': ['', '', 'ssss', 'sesse', 'srssr', 'sssss', 'ssMMs', 'ssss.']}


def head(hair, face):
    rows = [r.replace('ssss.', 'sssss') if hair == 'long' else r for r in FACE[face]]      # no gap between the chin and long hair
    hairs = HAIR[hair]
    if face == 'up' and hair in ('short', 'long'):      # the forehead shows, or dark eyes are lost in dark hair
        hairs = [hairs[0], '.hhssss'] + hairs[2:]
    return [(a + b[len(b) - 7 + len(a):] if len(a) < 7 else a) for a, b in zip(hairs, rows)]


TORSO = ['.jjjjJ.'] * 5


def chain(T, pts, look, hand=1, tone='J'):
    for i, (x, y) in enumerate(pts):
        T.dot(x, y, *look['s' if i >= len(pts) - hand else tone])


def path(a, c, n):
    """The n pixels of an arm from shoulder a to hand c, each sharing an edge with the next; what is too long hangs at the elbow."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    spare = n - 1 - abs(dx) - abs(dy)
    if spare < 0 or spare % 2:
        raise ValueError(f'an arm of {n} pixels does not end at {c} from {a}')
    s = 1 if dx > 0 else -1
    low, up = spare // 2 + max(dy, 0), spare // 2 + max(-dy, 0)
    out = [a]
    for i, j in [(0, 1)] * low + [(s, 0)] * (abs(dx) - (up > 0)) + [(0, -1)] * up + [(s, 0)] * (up > 0):
        out.append((out[-1][0] + i, out[-1][1] + j))
    return out


#      columns of the near foot from its place under the hip for each sixth of a double step, None in the air; the far
#      foot is half a round behind. A foot stands for four poses while the body passes over it, then swings for two
STEPS = (-1, None, None, 2, 1, 0)


def feet(s, half=0):
    """(columns, rows off the ground) of the near and the far foot."""
    k, way = s
    out = []
    for i in (k + 3 * half, k + 3 * half + 3):
        d = STEPS[i % 6]
        up = d is None
        d = i % 6 - 1 if up else d
        out.append((d if way > 0 else 1 - d, int(up)))
    return out


def legs(T, x, foot, w, s, half=0, n=7):
    """Two trouser legs of n rows, shoe and hip counted; s: (sixth, way) of the step. half: this one starts on the other foot."""
    near, far = feet(s, half)
    for (dx, lift), t, shoe in ((far, 'T', 'K'), (near, 't', 'k')):
        for j in range(n - 1 - lift):      # j counts up from the shoe
            for i in (0, 1):
                T.dot(x + 2 + dx + i, foot - j - lift, *w[shoe if j == 0 else t])
    for i in range(5):
        T.dot(x + 1 + i, foot - n + 1, *w['t' if i < 3 else 'T'])


def person(T, x, foot, w, hair, face='', flip=False, drop=0, s=(0, 1), half=0, n=7):
    legs(T, x, foot, w, s, half, n)
    T.sprite(TORSO, x, foot - n + drop, w, flip=flip)
    T.sprite(head(hair, face), x, foot - n - 5 + drop, w, flip=flip)


GIRL = look('fair', ('sv_straw', 5.4), ('sv_cloth_teal', 5), ('sv_denim', 5))
OLD = look('wheat', ('sv_hair', 9.6), ('sv_jacaranda', 6), ('sv_denim', 6))
MAN = look('coffee', ('sv_hair', 1.6), ('sv_cloth_yellow', 6), ('sv_slate', 6))
GINGER = look('fair', ('sv_ginger', 4), ('sv_paint_green', 6.4))
TALL = look('chestnut', ('sv_hair', 1.6), ('sv_shirtblue', 6.4), ('sv_slate', 4))
CHILD = look('olive', ('sv_hair', 2.4), ('sv_wallpink', 6), ('sv_denim', 5))
GREY = look('olive', ('sv_hair', 7.6), ('sv_boatblue', 5), ('sv_greystone', 5.4)) | {'T': ('sv_greystone', 3.4)}

DISH = {'r': ('sv_tractorred', 5), 'R': ('sv_tractorred', 6.2), 'g': (LEAF, 5.4), 'G': (LEAF, 3.6), 'b': ('sv_boatblue', 4), 'B': ('sv_boatblue', 6), 'y': ('sv_cloth_yellow', 6), 'Y': ('sv_cloth_yellow', 7.6), 'v': ('sv_icemorning', 5),
        'V': ('sv_steel', 6), 'o': ('sv_tangerine', 6.4), 'O': ('sv_tangerine', 5), 'n': (WOOD, 5), 'c': ('sv_cloth_teal', 4), 'C': ('sv_cloth_teal', 3), 'f': ('sv_steel', 8.4)}
DISHES = [(2, ['.gY.', 'yYyg', 'bbbb', '.bb.']), (8, ['oO', 'oO', 'oO', 'oO']), (11, ['..g.', '.rR.', 'rRrr', 'cccc', '.CC.']), (18, ['.gY..', 'BBBBB'])]


LONG = 25      # columns of the table


def table(T, x, top):
    n = LONG
    for i in range(n):
        for j in range(5):
            T.dot(x + i, top + j, CLOTH, 7.6 if j < 3 else (5.6 if j == 3 else 5) - .6 * (i % 5 == 2))
    for i in (0, n - 1):
        for j in range(4):
            T.dot(x + i, top + j, WOOD, 5 - (j == 3))
    for i in (7, 15):
        for j in range(5, 8):
            T.dot(x + i, top + j, WOOD, 2.4)
    for i in (0, n - 1):
        for j in range(5, 10):
            T.dot(x + i, top + j, WOOD, 4)


def shade(T, x0, x1, y0, y1, by=-1):
    y = YY - T.dy
    T.lift((XX >= x0) & (XX <= x1) & (y >= y0) & (y <= y1) & (T.name == T.index(GRASS)), by)


def bent(corners, n):
    """The pixels along straight pieces from corner to corner; an arm must come to n of them."""
    out = [corners[0]]
    for x, y in corners[1:]:
        while out[-1] != (x, y):
            a, b = out[-1]
            out.append((a + (x > a) - (x < a), b + (y > b) - (y < b)))
    if len(out) != n:
        raise ValueError(f'an arm of {n} pixels has {len(out)}: {corners}')
    return out


def hold(T, pts, w, thick, tone='J', shadow=False):
    """An arm that ends in a hand of two by two pixels: the last two of the arm and the row above (-1) or below (1) them."""
    chain(T, pts, w, 2, tone)
    for x, y in pts[-2:]:
        T.dot(x, y + thick, *w['s'])
        if shadow:
            T.dot(x, y + 1 + (thick > 0), *w['m'])


def table_party(T, q):
    """Three stand behind the table, one at its far end: hands on its edge, up, and off with it."""
    x, up, s, face = HOME[0] + gone(TABLE_GO, q), at_pose(TABLE_UP, q), step(TABLE_GO, q), at_pose(LOOKS, q)
    top = 53 - up
    shade(T, x, x + 24, 56, 62, -2.2)
    shade(T, x + 27, x + 33, 61, 61)
    drop = int(up == 1)
    three = (0, GINGER, 'wreath', 7), (9, TALL, 'short', 7), (16, CHILD, 'long', 6)
    for i, w, h, n in three:
        person(T, x + i, 60, w, h, face, drop=drop, s=s, half=i == 9, n=n)
    table(T, x, top)
    for i, w, h, n in three[::-1]:
        y = 49 + drop + (n == 6)
        up_there = up > 0
        for a in (x + i, x + i + 6):      # straight down to the edge; when the edge comes up, the elbow goes out
            small, way = n == 6, 1
            if small:      # the child's shoulders are a column further in, the hands closer and a row nearer
                way = 1 if a == x + i else -1
                a += way
            pts = [(a, y), (a - way * up_there, y), (a - way * up_there, top), (a + way, top)]
            hold(T, bent(pts, 5 if small else 6), w, 1 if small else -1, shadow=True)
    for i, rows in DISHES:
        T.sprite(rows, x + i, top + 1 + (i == 18), DISH)
    # the one at the far end: an arm across to the table's edge while it is carried, both hanging while it stands
    lifts = 7 < q < 31
    bend = 2 - up if lifts else 0
    b, y, w = x + LONG + 1, 50 + bend, GREY
    person(T, b, 60, w, 'short', face, True, drop=bend, s=s, half=1)
    if lifts:
        for j in range(5):
            T.dot(b + 1, 49 + bend + j, *w['j'])
        hold(T, bent([(b + 2, y), (b + 2, top + 2), (x + LONG - 2, top + 2)], 9), w, 1, 'D')
    else:
        for a, side in ((b + 1, -1), (b + 5, 1)):
            chain(T, bent([(a, y), (a + side, y), (a + side, y + 7)], 9), w, 2, 'D')


def chair_party(T, q):
    x, up, s, face, eat = HOME[1] + gone(CHAIR_GO, q), at_pose(CHAIR_UP, q), step(CHAIR_GO, q), at_pose(LOOKS, q), at_pose(EATS, q)
    seat = 58 - up
    grip = 7 < q < 31
    drop = 3 - up if grip else 0
    shade(T, x, x + 22, 63, 63)
    person(T, x, 62, GIRL, 'wreath', face, drop=drop, s=s)
    person(T, x + 16, 62, MAN, 'short', face, True, drop=drop, s=s, half=1)
    w = OLD
    for i in (8, 14):      # the chair, from the front: posts, seat, legs
        for j in range(-6, 5):
            T.dot(x + i, seat + j, WOOD, 3.4)
    for i in range(9, 14):
        T.dot(x + i, seat + 1, WOOD, 2.6)
    T.sprite(['.jjjjj.', '.jjjjj.', '.jjjjj.', '.jjjjj.', '.ttttt.', '.tt.TT.', '.tt.TT.', '.tt.TT.', '.kk.KK.'], x + 8, seat + 3, w)
    T.sprite(head('bun', 'open' if eat == 'fork' else 'oldest'), x + 8, seat - 5, w)
    # the plate before her, the fork between it and her mouth
    T.sprite(['yrgy', 'BBBB'], x + 8, seat - 2, DISH)
    chain(T, [(x + 8, seat - 4), (x + 7, seat - 3), (x + 7, seat - 2), (x + 8, seat - 1), (x + 9, seat - 1)], w)
    if eat == 'fork':
        chain(T, [(x + 14, seat - 4), (x + 14, seat - 3), (x + 14, seat - 2), (x + 13, seat - 2), (x + 13, seat - 3)], w)
        T.dot(x + 13, seat - 4, *DISH['f'])
        T.dot(x + 13, seat - 5, *DISH['f'])
        T.dot(x + 13, seat - 6, *DISH['Y'])
    else:
        chain(T, [(x + 14, seat - 4), (x + 14, seat - 3), (x + 14, seat - 2), (x + 13, seat - 2), (x + 12, seat - 2)], w)
        T.dot(x + 12, seat - 3, *DISH['f'])
    for a, b, w in ((x + 3, x + 7, GIRL), (x + 19, x + 15, MAN)):
        hold(T, path((a, 52 + drop), (b, seat + 1 if grip else 54), 9), w, -1)


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    backdrop(T, q, art)
    birch(T, art, 14, 45, .8, ((8, 0), (20, 1), (31, 0), (38, 1)))
    rain(T, q, art)
    barn(T, art)
    birch(T, art, 3, 52, 1.4, ((5, 0), (17, 1), (27, 0), (34, 1), (43, 0), (49, 1)))
    leaves(T, art)
    T.dy = UP * art
    table_party(T, q)
    chair_party(T, q)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'everybody lifts')


if __name__ == '__main__':
    skies = {'the shower': [(y, pk.shade(SKY, s)) for y, s in ((0, .2), (25, .8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
