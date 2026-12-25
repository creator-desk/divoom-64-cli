"""midsummer-horse: one of the Kansas series, for 17 June 2028. A small girl throws a wreath of daisies at a tall wooden horse, and it lands on a real one. For a 64x64 LED panel.

The picture. A fresh forenoon on a leafy corner of a small town: a house of green boards, one of blue, plain windows, a pavement that turns the corner and a grey street. On a block stands a wooden horse as tall as a door, red, with posts for legs and flowers of our own on it: a yellow one, a blue one and a garland of leaves. Under its nose a girl of seven with brown plaits and a blue dress. On the street a chestnut horse with a pale mane waits before a small cart, one hind leg resting, its head hanging; on the bench its driver, a man of sixty with grey hair and a green shirt.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She holds the wreath up on her toes and is nowhere near. She lets it hang, bends her knees and throws. It sails over the red neck and past the ears, turning; the live horse pricks its ears, looks up, and has it over the nose. The head goes up as high as it will go and the wreath slides down the neck into its place. There it stands, very proud, and tosses its head once; the driver lifts the reins, the girl hops. Then the horse bows, the wreath slides off over its nose, and it eats it, flower by flower, chewing, back where it began. The girl takes the next one out of her basket.

How the loop closes. The wreath is eaten in view and the horse's head is down again, as at the start. The basket always looks equally full: that is the licence of the loop.

The face. The light text pair stands in one deep tone of a street tree's leaves; behind the leaves the upper storeys show at both sides. Nothing moves above row 28 between columns 10 and 54: the wreath's highest ring begins at row 31. The art version opens the tree up to the houses and the sky.

Facts, each from a page that was read. The town's visitors bureau: founded in 1869 by immigrants from Sweden, whose traditions are part of everyday life there; a midsummer festival with music, dancing and things for families; colorful horses, after the carved wooden ones of Sweden, as public art and a sign of that heritage. The festival's own page gives third Saturdays of June. Kansas Sampler Foundation: the carved horse is stubby and has no tail, and the ones in the town's streets are pony sized and made of fiberglass. Ours is of wood, stands on a block and copies none of them, nor the usual harness pattern. Kansas Wildflowers and Grasses: ox-eye daisies flower in May and June. Montana State University Extension: horses graze them. Virginia Cooperative Extension: horses are measured at the withers, in hands of four inches. Mad Barn, table of breeds: about 1.52 m at the withers for a light breed and about 1.54 m for the smallest draft breed in it.

Sizes. Between 10 and 11 px to the metre. The live horse is 17 px at the withers, 1.6 m; the girl 14 px, about 1.3 m; the wooden horse 25 px with its block, 2.4 m, a little more than the door beside it; the driver 13 px from crown to shoe as he sits. The wreath is 5 px or half a metre across so that its hole can be seen, larger than life by about a half; its flowers are single dots.

Nobody here is a real person, the corner is none in particular, and there is no lettering.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'midsummer-horse'
FRAMES, SPEED = 48, 200
META = {"title": "Midsummer Wreath", "category": "holiday",
        "description": "Midsummer Saturday in Lindsborg, Kansas. A small girl throws a wreath of daisies at the tall red horse on the corner. It sails past and lands round the neck of a real one, bored in front of its cart, which has never stood so straight in its life. Then it bows, and eats the prize. There are more in the basket. "
                       "#kansas #lindsborg #midsummer #horse #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'ks_tractorred': pk.make_ramp(['#3C0E1C', '#7C1620', '#B82420', '#E04C30', '#F49A72', '#FFE6D0']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'ks_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_drayhorse': pk.make_ramp(['#1C1020', '#46221E', '#7E4028', '#B46E3C', '#E0AA72', '#FCE8C4']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_wallgreen': pk.make_ramp(['#123A44', '#22665C', '#4A9A74', '#8AC48C', '#C6E0AE', '#F6F6D8']),
    'ks_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'ks_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_junecrown', 'ks_icemorning',)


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


# ---- the story, pose by pose (32 poses)
GIRL_AT = {0: 'up', 1: 'tip', 2: 'up', 3: 'low', 4: 'dip', 5: 'reach', 6: 'throw', 9: 'hope', 12: 'hang', 15: 'cheer', 16: 'hop', 17: 'cheer', 19: 'hop', 20: 'cheer', 21: 'hang', 26: 'stoop', 28: 'low', 30: 'up', 31: 'tip'}
GIRL_LOOK = {0: 'up', 3: 'level', 26: 'down', 28: 'level', 30: 'up'}
HORSE_AT = {0: 'low', 10: 'half', 12: 'high', 18: 'toss', 19: 'high', 22: 'half', 23: 'low'}
EARS = {0: 'slack', 7: 'up', 22: 'slack'}
#      the wreath: its middle and its view while it is in the air; then the place it hangs on the horse; then what is left of it on the ground
FLIGHT = {5: (11, 41, 'a'), 6: (14, 36, 'b'), 7: (19, 33, 'c'), 8: (24, 35, 'a'), 9: (27, 40, 'b')}
WORN = {10: 'nose', 11: 'cheek', 12: 'throat', 13: 'neck', 22: 'slip', 23: 'bow', 24: None}
EATEN = {24: 12, 25: 12, 26: 9, 27: 5, 28: 2, 29: 0}
CHEW = {0: 0, 26: 1, 27: 0, 28: 1, 29: 0, 30: 1, 31: 0}
MAN_AT = {0: 'rest', 16: 'greet', 21: 'rest'}
MAN_LOOK = {0: 'level', 23: 'down', 27: 'level'}
DAISY = 'ks_lastsnow'

# ---- the wooden horse: posts for legs, two stubs for ears, no knees, and it never moves
RED = 'ks_tractorred'
TOY = {'r': (RED, 4.4), 'R': (RED, 5.6), 'd': (RED, 3.0), 'D': (RED, 2.0), 'w': (DAISY, 8.6), 'z': ('ks_cloth_yellow', 6.4), 'q': ('ks_cloth_yellow', 4.0), 'x': ('ks_honeywood', 2.6), 'y': ('ks_cloth_yellow', 5.4), 'b': ('ks_boatblue', 6.4), 'g': ('ks_junecrown', 5.6), 'e': ('ks_hair', .4),
       'B': ('ks_honeywood', 5.0), 'L': ('ks_honeywood', 6.6), 'V': ('ks_honeywood', 3.0)}
WOODEN = ['....R..R........',
          '....RRRRR.......',
          '..RRRrrrrR......',
          'RRRrerrrrrR.....',
          'RrrrrrrrrrrR....',
          'rrrrrrrrrrrr....',
          'ddrd.rrrrrrr....',
          '.....rrrrrrrr...',
          '.....rbbrrrrrRRR',
          '.....rbwbrzzqzrr',
          '.....rrbbqzzzzzr',
          '.....grrrzzxxzzr',
          '.....rgrrzzxxzrg',
          '.....rrgyrzzqzgd',
          '.....rrrrggyggdd',
          '.....rrrddddddrr',
          '.....rrr.DD.DDrr',
          '.....rrr.DD.DDrr',
          '.....rrr.DD.DDrr',
          '.....rrr.DD.DDrr',
          '.....rrr.DD.DDrr',
          '.....rrd.DD.DDrd',
          '....LLLLLLLLLLLL',
          '...BBBBBBBBBBBBB',
          '...VVVVVVVVVVVVV']


# ---- the live horse, facing left: a trunk with four jointed legs, and a neck and head drawn by hand for each pose; columns count from the chest, rows from the withers
COAT = 'ks_drayhorse'
HIDE = {'o': (COAT, 4.0), 'h': (COAT, 5.2), 'u': (COAT, 2.8), 'f': (COAT, 2.2), 'k': (COAT, .4), 'm': ('ks_straw', 7.0), 'M': ('ks_straw', 5.4), 'e': ('ks_hair', .2), 'n': (COAT, 2.0),
        'c': ('ks_hair', 1.4), 'C': ('ks_honeywood', 5.4)}
TRUNK = ['....hho.........',
         '..oohhhhhhhhhhhhh',
         '.oooooooooooooooo',
         '.oooooooooooooooo',
         'ooooooooooooooooo',
         'ooooooooooooooooo',
         '.oooooooooooooooo',
         '.ouuuuuuuuuuooooo',
         '..oo.ff.....uoooo',
         '..oo.ff......ffoo',
         '..oo.ff......ffoo',
         '..oo.ff.......foo',
         '..oo.ff......ff.oo',
         '..o..f.......f..oo',
         '..o..f......ff.oo',
         '..oo.ff.....f..oo',
         '.kkk.kk.....k.kkk']
TAIL = ['mm..', '.mM.', '.mM.', '..mM', '..mM', '..mM', '..mM', '..M.', '..M.']           # from the top of the rump, a column out, to a point above the hock
#      neck and head: the column of the first letter, the row of the first line (from the withers), the drawing
NECK = {
    'low': (-8, 0, ['..........mmhoo',
                    '.......mmmooooo',
                    '....mmmoooooooo',
                    '..hmmoooooooooo',
                    '.hoooooooooo...',
                    '.oooooouuu.....',
                    '.oeoouuu.......',
                    '.oooouu........',
                    'oooou..........',
                    'oooo...........',
                    'nooo...........',
                    'nnn............']),
    'half': (-8, -5, ['...hmm.......',
                      '..hoomm......',
                      '..oeohmm.....',
                      '.oooouohmm...',
                      '.ooouooohmm..',
                      'noou.oooohhmm',
                      'nnu...ooooooo',
                      '......ooooooo',
                      '.......oooooo',
                      '.......oooooo',
                      '........ooooo']),
    'high': (-6, -8, ['...hhmm......',
                      '..mooohm.....',
                      '..ooeoohm....',
                      '.ooooohhmm...',
                      '.ooouooohmm..',
                      'nnou.ooohhmm.',
                      'nn...ooohhmmm',
                      '....ooooohhhm',
                      '....ooooooooo',
                      '.....oooooooo',
                      '.....oooooooo']),
    'toss': (-7, -8, ['..hhhhmm......',
                      '.ooeooohm.....',
                      'oooooooohm....',
                      'nooooooohmm...',
                      'n..uuooohhmm..',
                      '.....ooohhmmm.',
                      '.....oooohhmmm',
                      '.....ooooohhhm',
                      '.....ooooooooo',
                      '......oooooooo',
                      '......oooooooo']),
}
#      the two ears, from the withers: slack ones lie out to the side
EAR = {('low', 'slack'): ((-6, 3), (-7, 3), (-7, 4)), ('low', 'up'): ((-8, 5), (-8, 4), (-6, 3), (-6, 2)), ('half', 'up'): ((-5, -6), (-3, -6), (-3, -7)), ('half', 'slack'): ((-5, -6), (-3, -6), (-2, -5)),
       ('high', 'up'): ((-3, -9), (-1, -9), (-1, -10)), ('toss', 'up'): ((-3, -9), (-1, -9), (-1, -10))}
BIT = {'half': (-5, 0), 'high': (-4, -3), 'toss': (-5, -4)}
#      the near half of the wreath on the horse, both ends going out of sight behind: column and row of the drawing from the withers
WORN_AS = {'nose': (-8, -2, ['.y...', '.wwg.', '...wy', '....w']),
           'cheek': (-5, -5, ['w..', 'yw.', '.ww', '.gw', '.wy', '.wg', '.w.']),
           'throat': (-3, -5, ['.....w', '....yw', '..wwg.', 'ywww..', 'gy....']),
           'neck': (-2, -2, ['......w', '.....yw', '...wwg.', '.wwyw..', 'wyg....']),
           'slip': (-3, -5, ['.w.', '.yw', '.ww', '.wg', 'ww.', 'yw.', 'gw.']),
           'bow': (-9, 8, ['.....yw', '..wwwg.', 'wyww...', 'w......'])}


def wreath_on(T, x, top, how):
    dx, dy, rows = WORN_AS[how]
    T.sprite(rows, x + dx, top + dy + len(rows) - 1, BLOOM)


def live(T, x, foot, q):
    top, pose = foot - len(TRUNK) + 1, at_pose(HORSE_AT, q)
    T.sprite(TRUNK, x, foot, HIDE)
    dx, dy, rows = NECK[pose]
    T.sprite(rows, x + dx, top + dy + len(rows) - 1, HIDE)
    for i, j in EAR[pose, at_pose(EARS, q) if (pose, at_pose(EARS, q)) in EAR else 'up']:
        T.dot(x + i, top + j, COAT, 5.2 if i > -7 else 3.0)
    if pose == 'low' and at_pose(CHEW, q):
        T.dot(x - 7, top + 12, COAT, 2.0)
        T.dot(x - 5, top + 11, COAT, 3)
    for i, j in ((4, 0), (3, 1), (3, 2), (2, 3), (2, 4), (1, 5), (1, 6)):       # the collar, and one trace from it to the cart
        T.dot(x + i, top + j, *HIDE['c'])
        T.dot(x + i + 1, top + j, *HIDE['C' if j % 3 == 1 else 'c'])
    for i in range(4, 20):
        T.dot(x + i, top + 5, COAT, 1.2)
    for i, j in ((7, 0), (8, 0), (7, 1), (8, 1)):                                # the pad behind the neck that the rein runs through
        T.dot(x + i, top + j, *HIDE['c'])
    T.sprite(TAIL, x + 16, top + len(TAIL), HIDE)


def reins(T, x, foot, hand, q):
    """One thin line: from the hand in one slant to the pad behind the neck, with air under it; from there to the bit while the head is up."""
    top, pose = foot - len(TRUNK) + 1, at_pose(HORSE_AT, q)
    ways = [(hand, (x + 9, top))]
    if pose in BIT:
        ways.append(((x + 6, top), (x + BIT[pose][0] + 1, top + BIT[pose][1])))
    for k, ((x0, y0), (x1, y1)) in enumerate(ways):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1):
            T.dot(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), COAT, 2.8 if k else 2.0)


# ---- the wreath in the hand and in the air: twelve pixels in every view, always with a hole
BLOOM = {'w': (DAISY, 9.0), 'y': ('ks_cloth_yellow', 6.4), 'g': ('ks_junecrown', 6.8)}
RING = {'a': ['.wwy.', 'w...w', 'w...w', 'y...w', '.wgw.'], 'b': ['..wwy', '.w..w', 'w...w', 'w..y.', 'wgw..'], 'c': ['ywg..', 'w..w.', 'w...y', '.w..w', '..www'], 'flat': ['.wwyww', 'g....w', 'wywwg.']}


def ring(T, x, y, view):
    rows = RING[view]
    T.sprite(rows, x - 2, y + len(rows) // 2, BLOOM)


# ---- the girl, facing right: x the left column of a body four wide, foot the row of her soles
HAIR = 'ks_hair'
KID = {'h': (HAIR, 3.6), 'H': (HAIR, 2.4), 's': ('ks_skinwheat', 5.6), 'S': ('ks_skinwheat', 4.6), 'n': ('ks_skinwheat', 5.2), 'e': (HAIR, .3), 'o': ('ks_boatblue', 4.8), 'O': ('ks_boatblue', 3.6), 'k': ('ks_coral', 4.6), 'K': ('ks_coral', 3.6),
       't': ('ks_coral', 5.6)}
FACE = {'level': ['.hhhh..', 'hhhhhh.', 'hhsses.', 'hhssssn', '.hssss.', '..SS...'], 'up': ['.hhhh..', 'hhhsss.', 'hhssesn', 'hhssss.', '.hssss.', '..SS...'], 'down': ['.hhhh..', 'hhhhhh.', 'hhhsss.', 'hhssesn', '.hssss.', '..SS...']}
#      each arm as seven pixels that share edges, from the shoulder (column from the body's left edge, row from its first); the last is the hand, which gets one more pixel beside it
ARM = {'up': '3,0 4,0 5,0 5,-1 6,-1 6,-2 7,-2', 'low': '3,0 3,1 4,1 4,2 5,2 5,1 6,1', 'throw': '3,0 4,0 5,0 6,0 7,0 7,-1 8,-1',
       'hope': '3,0 3,1 3,2 4,2 4,1 5,1 5,0', 'hang': '3,0 4,0 4,1 4,2 5,2 5,3 5,4', 'cheer': '3,0 4,0 5,0 6,0 6,-1 7,-1 7,-2', 'stoop': '4,2 5,2 6,2 6,3 7,3 7,4 8,4'}
ARM = {k: [tuple(map(int, c.split(','))) for c in v.split()] for k, v in ARM.items()}
HOLD = {'up': (2, -3), 'low': (0, 3)}                         # the middle of the ring from the hand


OUT = {'hope', 'cheer', 'stoop'}                                                # there the hand is two wide, turned outward


def reach(T, way, skin, sleeve, more=(0, -1)):
    """An arm of seven pixels: three of sleeve, three bare, and a hand two pixels wide."""
    if len(set(way)) != 7 or any(abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1 for a, b in zip(way, way[1:])):
        raise ValueError(f'not an arm: {way}')
    for i, p in enumerate(way):
        T.dot(*p, *(sleeve if i < 3 else skin))
    T.dot(way[-1][0] + more[0], way[-1][1] + more[1], *skin)


GIRL_X = 3
#      bent beside the block: back slanting, knees forward, the plait hanging
BENT = ['...hhhh...',
        '..hhhhhh..',
        '..hhhsss..',
        '..hhssesn.',
        '.HHhssss..',
        'hHOooo....',
        't.Oooo....',
        '.OOooo....',
        'OOoooo....',
        '..S.s.....',
        '.S.s......',
        '.KKkk.....']


def girl(T, foot, q):
    how, look = at_pose(GIRL_AT, q), at_pose(GIRL_LOOK, q)
    tip = (how in ('tip', 'reach', 'hop')) - (how == 'dip')                            # on her toes, or her knees bent before the throw
    pose = {'tip': 'up', 'reach': 'throw', 'hop': 'cheer', 'dip': 'low'}.get(how, how)
    x, top = GIRL_X, foot - 7 - tip
    way = [(x + i, top + j) for i, j in ARM[pose]]
    more = (1, 0) if pose in OUT else (0, -1)
    if pose == 'stoop':
        T.sprite(BENT, x - 1, foot, KID)
        reach(T, way, KID['s'], KID['O'], more)
        return
    held = pose in HOLD and (q < 5 or q >= 28)
    at = held and (way[-1][0] + HOLD[pose][0], way[-1][1] + HOLD[pose][1])
    for i, far in ((0, True), (2, False)):
        for j in range(3 + tip):
            T.dot(x + i, foot - j, *KID[('K' if far else 'k') if j <= max(tip, 0) else ('S' if far else 's')])
        if tip < 1:
            T.dot(x + i + 1, foot, *KID['K' if far else 'k'])
    for j in range(5):
        for i in range(-1 if j > 3 else 0, 5 if j > 3 else 4):
            T.dot(x + i, top + j, *KID['O' if i <= 0 else 'o'])
    back = pose == 'cheer'                                                      # her head goes back when she cheers
    T.sprite(FACE[look], x - 1 - back, top - 1, KID)
    for j, t in enumerate('HhHht'):                                            # one plait on her back, its tie at the end
        T.dot(x - 1 - back - (j > 1), top - 2 + j, *KID[t])
    if held:
        ring(T, *at, 'a')
    reach(T, way, KID['s'], KID['O'], more)
    if pose == 'hope':                                                          # the other hand, held in the first
        T.dot(way[-1][0] + 1, way[-1][1] + 1, *KID['S'])


# ---- the cart, cut by the right edge, and its driver on the bench
MAN = {'h': (DAISY, 5.6), 'H': (DAISY, 4.4), 's': ('ks_skincoffee', 5.0), 'S': ('ks_skincoffee', 4.0), 'n': ('ks_skincoffee', 4.6), 'e': (HAIR, .2), 'o': ('ks_paint_green', 5.4), 'O': ('ks_paint_green', 4.2), 'q': ('ks_denim', 3.4), 'Q': ('ks_denim', 2.4), 'k': (HAIR, 1.6)}
HIS = {'level': ['.hhhh.', '.hhhhh', '.ssshh', '.sessh', 'nssss.', '.ssss.', '..SS..'], 'down': ['......', '.hhhh.', '.hhhhh', '.sshhh', '.sessh', 'nssss.', '.ssss.']}
SEAT, PAINT = 55, 'ks_honeywood'


def cart(T, foot):
    """A small open cart: floor, footboard and bench, a wheel."""
    for y in range(foot - 12, foot - 7):
        for x in range(58, 64):
            T.dot(x, y, PAINT, 7.4 if y == foot - 12 else 5.4 if x < 63 else 4.4)
    for x in range(52, 64):
        T.dot(x, foot - 8, PAINT, 6.6)
        T.dot(x, foot - 7, PAINT, 4.0)
    for i, j in ((52, -9), (52, -10), (51, -10), (51, -11)):
        T.dot(i, foot + j, PAINT, 5.0)
    cx, cy = 58.5, foot - 4.0
    r, a = np.hypot(XX - cx, YY - cy), np.arctan2(YY - cy, XX - cx)
    T.put(r < 3.6, 'ks_greystone', 2.6)
    T.put((r < 3.6) & (np.abs(np.cos(2 * a)) < .42), 'ks_honeywood', 4.4)
    T.put((r >= 3.3) & (r < 4.6), 'ks_honeywood', 3.0)
    T.put(r < 1.1, 'ks_honeywood', 7.0)


#      the arm that holds the reins, at rest and lifted
REIN_ARM = {'rest': ((58, -18), (58, -17), (57, -17), (57, -16), (56, -16), (55, -16), (55, -17)), 'greet': ((58, -18), (57, -18), (56, -18), (55, -18), (54, -18), (53, -18), (53, -19))}


def driver(T, foot, q):
    for y in range(6):
        for x in range(57, 61):
            T.dot(x, foot - 19 + y, *MAN['O' if x == 60 else 'o'])
    for x in range(55, 61):                                                     # one leg seen: thigh, bend, shin, shoe on the floor of the cart
        T.dot(x, foot - 13, *MAN['q'])
        T.dot(x, foot - 12, *MAN['q' if x < 57 else 'Q'])
    for y in (-11, -10):
        T.dot(55, foot + y, *MAN['q'])
        T.dot(56, foot + y, *MAN['Q'])
    for x in (54, 55, 56):
        T.dot(x, foot - 9, *MAN['k'])
    T.sprite(HIS[at_pose(MAN_LOOK, q)], SEAT, foot - 19, MAN)
    reach(T, [(i, foot + j) for i, j in REIN_ARM[at_pose(MAN_AT, q)]], MAN['s'], MAN['O'], (-1, 0))


# ---- the street
WALL, BOARDS, LEAF, PAVE = 'ks_wallgreen', 'ks_shirtblue', 'ks_junecrown', 'ks_greystone'
SPLIT = 43                                                                      # the column where the green house ends and the cream one begins


def houses(T, art, d):
    low = 50 + d
    T.put(YY < 50, 'ks_icemorning', whole(np.interp(YY, (0, 20), (3.4, 5.4)), 4))
    roof = 7 if art else 8
    a, b = (XX < SPLIT) & (YY >= roof) & (YY < low), (XX >= SPLIT) & (YY >= roof + 4) & (YY < low)
    T.put(a, WALL, 4.0 - .5 * ((YY - low) % 3 == 0))
    T.put(b, BOARDS, 4.6 - .5 * ((YY - low) % 3 == 0))
    T.put(a & (YY < roof + 2), WALL, 6.4)
    T.put(b & (YY < roof + 6), 'ks_rowbrick', 4.0)
    T.put(a & (XX == SPLIT - 1), WALL, 3.0)
    T.put(a & (YY >= low - 2), WALL, 2.4)
    T.put(b & (YY >= low - 2), BOARDS, 3.0)
    for x, y, w, h, on in WINDOWS[art]:
        y = y + d if y > 26 else y
        n = WALL if x < SPLIT else BOARDS
        m = (XX >= x - 1) & (XX <= x + w) & (YY >= y - 1) & (YY <= y + h)
        T.put(m, n, 7.0)
        g = (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)
        T.put(g, 'ks_boatblue', whole(1.6 + 2.4 * ((XX - x + YY - y) % 7 < 2), 2))
    door = (XX >= 25) & (XX <= 31) & (YY >= 28 + d) & (YY < low)
    T.put(door, WALL, 2.6)
    T.put(door & (XX > 25) & (XX < 31) & (YY > 28 + d), WALL, 1.8)


WINDOWS = {True: ((5, 14, 5, 7, 0), (17, 14, 5, 7, 0), (30, 14, 5, 7, 0), (48, 18, 5, 7, 0), (57, 18, 5, 7, 0), (46, 32, 7, 7, 0)), False: ((1, 13, 4, 8, 0), (58, 16, 4, 7, 0), (46, 33, 7, 6, 0))}
MASS = {True: ((2, 1, 12, 7), (16, -2, 11, 6), (58, 2, 12, 9), (45, -2, 10, 6), (63, 12, 5, 6)),
        False: ((14, 24, 9, 5), (24, 26, 9, 3.6), (34, 25, 9, 4.4), (45, 25, 9, 4.6), (52, 22, 7, 5), (8, 18, 6, 6), (7, 7, 6, 8), (57, 9, 6, 8), (56, 17, 5, 5), (3, 2, 7, 5), (61, 2, 6, 5))}


def leaves(T, art):
    """Boughs of a street tree: in the art version they come in from the upper corners, on the face they close over the clock in one deep tone."""
    on, s = np.zeros((N, N), bool), np.zeros((N, N))
    if not art:
        on = (YY < 25) & (XX > 7) & (XX < 57)
        s = np.where(on, np.interp(YY, (0, 12, 26), (.5, .8, 1.2)), 0)
    for i, (cx, cy, rx, ry) in enumerate(MASS[art]):
        r = np.hypot((XX + .5 - cx) / rx, (YY + .5 - cy) / ry) + .4 * (vn(XX, YY, 2.4, i) - .5)
        m = r < 1
        v = 3.0 - 1.9 * (YY - cy) / ry - .6 * (XX - cx) / rx + 2.4 * (vn(XX, YY, 1.7, 60 + i) - .5)
        s = np.where(m, np.maximum(v, 1.4), s)
        on |= m
    s = whole(np.clip(s, .5, 6.6), 1)
    if not art:                                                                 # the light comes in from the rim: behind the clock one even deep tone
        base = np.interp(YY, (0, 12, 26), (.5, .8, 1.2))
        far = np.maximum(np.abs(XX - 32) / 27, np.where(YY > 23, (YY - 23) / 5 + .7, 0)) + .2 * (vn(XX, YY, 2.4, 44) - .5)
        f = np.clip((far - .84) / .3, 0, 1)
        f = np.where((XX >= 10) & (XX <= 54) & (YY < 25), 0, f)
        s = np.where(f < .12, whole(base, 4), whole(np.clip(s * np.clip(f + .3, 0, 1), 1.2, 7), 1))
    for _ in range(4):
        five = np.stack([np.roll(s, d, (0, 1)) for d in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))])
        four = np.stack([np.roll(s, d, (0, 1)) for d in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
        s = np.where((five.min(0) > four.max(0)) | (five.max(0) < four.min(0)), four[0], s)
    T.put(on, LEAF, s)


def street(T, d):
    """The pavement turns the corner in front of us: a curb runs down from the houses to the lower edge; right of it the street."""
    low = 50 + d
    on = YY >= low
    edge = 30 - np.clip((YY - low - 5) * 1.1, 0, 30) ** 1.0 * .5 + 40 * (YY < low + 3)
    T.put(on, PAVE, 4.2)
    walk = on & (XX <= edge)
    T.put(walk, PAVE, 6.2)
    T.put(on & (XX > edge) & (XX <= edge + 1.2), PAVE, 7.4)
    T.put(on & (YY == low + 3) & (XX > 30), PAVE, 7.4)
    T.put(on & (YY == low), PAVE, 5.2)
    T.lift(walk & (YY > low + 1) & (vn(XX, YY * 1.8, 5.2, 21) > .62), -.8)     # soft leaf shade
    T.lift(on & (XX > edge + 2) & (YY > low + 4) & (vn(XX, YY * 1.8, 6.0, 9) > .64), -.6)


HORSE_X = 33
BASKET = ['..wyw..', '.g...w.', 'wwywgww', 'lololol', '.dldld.']
WEAVE = {**BLOOM, 'o': ('ks_straw', 6.0), 'l': ('ks_straw', 4.6), 'd': ('ks_straw', 2.6)}
SHADE = ((2, 9, 0), (13, 25, -5), (36, 55, 1))


def scene(p, art):
    q, d = p, -4 if art else 0
    T = Tones()
    houses(T, art, d)
    leaves(T, art)
    street(T, d)
    foot, kerb, toy = 61 + d, 60 + d, 55 + d
    T.lift((YY >= foot) & (YY <= foot + 1) & (XX > 35) & (XX < 64), -1.2)
    T.lift((YY == toy + 1) & (XX > 10) & (XX < 26), -1.4)
    T.lift((YY == kerb + 1) & (XX > 2) & (XX < 10), -1.2)
    T.sprite(WOODEN, 8, toy, TOY)
    T.sprite(BASKET, 13, kerb + 1, WEAVE)
    cart(T, foot)
    live(T, HORSE_X, foot, q)
    driver(T, foot, q)
    reins(T, HORSE_X, foot, {'rest': (54, foot - 18), 'greet': (51, foot - 19)}[at_pose(MAN_AT, q)], q)
    worn = at_pose({0: None, **WORN}, q)
    if worn:
        wreath_on(T, HORSE_X, foot - len(TRUNK) + 1, worn)
    left = at_pose({0: 0, **EATEN}, q)
    if left:
        dots = [(i, j, ch) for j, row in enumerate(RING['flat']) for i, ch in enumerate(row) if ch in BLOOM]
        for i, j, ch in sorted(dots, key=lambda t: t[0])[:left]:
            T.dot(23 + i, foot - 2 + j, *BLOOM[ch])
    girl(T, kerb, q)
    if q in FLIGHT:
        x, y, view = FLIGHT[q]
        ring(T, x, y + d, view)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'midsummer wreath')


if __name__ == '__main__':
    skies = {'the deep leaves': [(y, pk.shade(LEAF, s)) for y, s in ((0, .5), (12, .8), (25, 1.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
