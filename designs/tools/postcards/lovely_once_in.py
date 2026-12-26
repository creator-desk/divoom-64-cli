"""lovely-once-in: one of the Sweden series, for 21 June 2028. On the smooth pink granite of Bohuslän the first swimmer stands shivering to the waist in the sea, turns to the friends on the rock, puts his hands on his hips and calls that it is lovely; one leaps in, comes up shivering just the same, turns round and calls to the next. For a 64x64 LED panel.

The picture. Clear noon on the west coast: deep blue sky, low grey islands along the horizon, a dark blue sea that turns blue-green and clear toward us. From the right a broad back of pink granite slopes into it, with a long grey crack, a little yellow-green lichen and the tide's dark line; a basket with a white cloth and a loaf stands on it, near the low end. In front at the left, in the water to the waist, a man of forty with wet brown hair, a brown beard and tanned skin, in a navy swim shirt with white stripes and long sleeves of a lighter navy. On the rock three friends: a fair woman of about thirty with a blond ponytail and a deep berry-red swim suit with sleeves to the elbow and short legs; a woman of about thirty a step in front between the two others, slim and as tall as the first, with brown skin, black hair in one round high bun, a yellow swim shirt, blue shorts and dark blue water shoes; and an old fair man with white hair, a short white beard along the jaw, a green shirt and blue shorts, both arms folded.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He is cold, and it is a joke: he looks at us and hugs himself, shoulders up, two level forearms one above the other and a flat hand on each upper arm; wet hair lies in a fringe with one short tuft at the side, brows level, nose and cheeks rosy, the teeth clenched and chattering. All of him shakes by one pixel and two short curved marks stand beside each shoulder. The friends do not look: the three talk among themselves, the two women turned to the old man, with small closed smiles. Then the swimmer turns to them, hands on his hips, chest out, chin up, a broad closed smile, and rises a little, much too proud: how lovely it is in here! They turn to him. The fair woman turns her head to the two others for three frames, well, then!, and just while she looks away he hugs himself again and shivers. She turns to the water and steps to the edge, he is proud again, and she runs and leaps from the tip of the rock, clear of her friend, the front leg bent at the knee and the back one trailing, arms out, ponytail flying; a low round splash. He wades aside to make room. She comes up shivering just the same, turned to us, and he joins in. The two on the rock have seen through it: from the moment she comes up the friend with the bun has folded her arms and turned to the old man with a broad smile, he smiles back, and her shoulders shake with laughing, while the two in the water grin at us through their teeth. Then the first swimmer turns round to the rock and she a moment later, and she puts her hands on her hips just as he did and calls to the two up there together, her head level, while the first one nods toward the rock.

How the loop closes. The two on the rock keep their arms folded and go on smiling at each other: no, thank you. They stay dry. The woman swims to the rock, and the next moment she stands up there, talking with the two others again. The first swimmer has waded back, alone, and has turned to us, shivering as before.

They stand on the ground. The quiet line of the water stays where it is at the waist, a dim shape of the legs shows under it, no hand ever goes above a shoulder, and nobody on the rock is alarmed.

The face. The clock stands on the clear sky; nothing changes above row 28 between columns 10 and 54, so the whole jump stays below it. The art version shows the same place nine rows higher, with two small clouds and more of the clear water in front, down to pale stones on the bottom.

Facts, each from a page that was read. County administrative board of Västra Götaland, on the reserve around Hållö: light red, soft slabs of granite, the smooth Bohus granite softly rounded, smooth ledges that tempt you down into clear blue water. The same board on Stångehuvud: rock domes with finely polished, soft shapes and clear scratches from the ice are typical there, and there is good bathing. Geological Survey of Sweden, two map descriptions of the region: the Bohus granite is its youngest and largest, 920 million years old. The site of the Stångehuvud reserve: water full of grit under the ice polished it. Swedish Meteorological and Hydrological Institute, report on the sea in June 2011: 16 to 17 degrees at the surface along the west coast, 2 to 3 more than normal, so 13 to 15 is what a swimmer can expect in that month.

Not found: a mean for the third week of June alone.

Sizes. Body measures are the middle values for men in the tables of the Ergonomics Center at North Carolina State University: 1.75 m tall, 1.44 m to the shoulder, 0.51 m across the shoulders. In water to the waist, about 1 m deep, three quarters of a metre of him is above it: 21 rows here, and the shoulders are 13 columns with the arms round them. An arm is ten columns long, bent at the elbow here. The friends stand farther off, 21 rows the man and the fair woman, and 22 without the bun the one who stands a step nearer, her eyes level with the fair woman's and her legs, from the top of the shorts, nine of them; about 12 px to the metre. Heads are 12 rows in front and 7 or 8 on the rock with hair and chin; the rock stands about 0.6 m above the water where she leaps.

Where it departs from life. All heads are too large for their bodies, because the joke is in the faces, those in front most of all. Nobody here is a real person, and the rock is none in particular.

New here: two ramps, `sv_skerryrose`, a pink granite greyer than any skin, because the carried one is the colour of a fair face, and `sv_mulberry`, the deep berry red of the swim suit, which stands off skin, sea and rock.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lovely-once-in'
FRAMES, SPEED = 48, 200
META = {"title": "Lovely Once You're In", "category": "cartoon",
        "description": "Noon on the smooth pink granite of Bohuslän. The first swimmer turns to the friends on the rock, puts his hands on his hips and calls: lovely! The chattering teeth are only for us. One of them believes it and jumps, comes up with exactly the same face, turns round, and calls to the next. "
                       "#sweden #swimming #summer #sea #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_greyboard': pk.make_ramp(['#2E3036', '#585C62', '#868A8C', '#AEB0AC', '#D4D4CC', '#F6F6F0']),
    'sv_birchgold': pk.make_ramp(['#26381E', '#5A7228', '#9CAA34', '#DCCA4C', '#F8EA90', '#FFFCE0']),
    'sv_rauk': pk.make_ramp(['#22244A', '#48486E', '#787892', '#A8A6B2', '#D4CECE', '#F8F2E8']),
    'sv_skerryrose': pk.make_ramp(['#352C44', '#6A5264', '#A67A82', '#D2A29E', '#EECCC2', '#FCF0E6']),
    'sv_mulberry': pk.make_ramp(['#2C0C2C', '#5C143E', '#92205A', '#C4467C', '#EA90AE', '#FBDCE6']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_aegeansky': pk.make_ramp(['#102660', '#1A4A96', '#2E78C6', '#62A8E2', '#A6D4F0', '#E8F6F6']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'sv_bun': pk.make_ramp(['#6A3420', '#AA6428', '#DC9C48', '#F4CC88', '#FCE8C2', '#FFFAEC']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_cove': pk.make_ramp(['#0A3C62', '#0E6C8C', '#22A2AC', '#70CCBE', '#B8E4C8', '#F0F2D2']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('sv_birchgold', 'sv_rauk', 'sv_skerryrose', 'sv_aegeansky', 'sv_cove', 'sv_slate',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY, SEA, ROCK = 'sv_aegeansky', 'sv_cove', 'sv_skerryrose'
UP = {False: 0, True: 9}           # the art version shows the same place nine rows higher
HORIZON, WATER = 34, 58            # the sea's far edge; the line of the water at the two swimmers
HER = 26                          # her column; at rest and calling one to the left

#      the story, pose by pose: the first swimmer, his column (he wades aside to make room for her, and back), the woman, the man with the white beard, the friend with the bun
HIS = {0: 'brr', 6: 'call', 8: 'brr', 10: 'call', 12: 'sun', 18: 'brr', 21: 'sun', 29: 'brr'}
HIM = {0: 13, 11: 12, 15: 11, 18: 9, 21: 7, 28: 8, 29: 10, 30: 11, 31: 12}
HE_NODS = 23, 25                      # his head one row down toward the rock while she calls
HERS = {0: 'talks', 6: 'looks', 8: 'talks', 10: 'steps', 11: 'runs', 12: 'leaps', 13: 'flies', 14: 'splash', 15: 'rings', 16: 'brr', 22: 'sun', 23: 'call', 27: 'swims', 28: 'talks'}      # at 8 she turns her head to the two others: well, then!
HER_SHAKES = 17, 18, 20, 21          # her column to the right; she holds still in the steps where he turns
RISES = 7, 23, 25                    # hands on hips, the whole body one row higher
SHE_LOOKS = {0: 'at him', 6: 'water', 16: 'knows', 28: 'at him'}      # the friend; knows: arms folded, a broad smile to the old man, and he smiles at her
SHE_LAUGHS = 17, 19, 21               # her head and shoulders bob up


CLOUD = ['..........wwwww.........', '....wwwwwwwwwwww........', '..wwwwwwwwwwwwwwwwwww...', 'vwwwwvvvwwwwwwvvvvwwwww.', '...vvvvvv..vvvvvvvv.....']


def ground(T, up):
    y = YY + up
    T.put(y < HORIZON, SKY, whole(np.interp(y, (9, 20, 33), (1.8, 2.9, 5.8)) if up else np.interp(y, (0, 12, 25, 28, 33), (.5, .8, 1.2, 2.4, 5.4)), 4))
    if up:
        for x, y1 in ((5, 7), (47, 12)):
            T.sprite(CLOUD, x, y1, {'w': ('sv_cloth_white', 7.4), 'v': ('sv_cloth_white', 5.8)})
    far = np.where(XX < 21, 31.6 - .7 * np.sin(XX * .33 + .6) - .5 * (XX < 13), np.where((XX > 24) & (XX < 36), 33, 99))
    T.put((y >= far) & (y < HORIZON), 'sv_rauk', whole(np.where(y < far + 1, 5, 4), 1))
    n = vn(XX * .28, y * 1.9, 2.2, 14)
    dash = .7 * (n > .68) - .6 * (n < .28)
    T.put(y >= HORIZON, SEA, whole(np.interp(y, (HORIZON, 42, 50, 60, 72), (3.4, 4.0, 4.7, 5.0, 4.2)) + dash, 2))
    T.put((y >= HORIZON) & (y < 37 + 5 * n), SKY, whole(np.interp(y, (HORIZON, 41), (2.4, 3.4)) + .5 * dash, 4))
    if up:      # pale stones on the bottom, seen through the clear water in front
        st = vn(XX * .6, y * 1.3, 2.4, 41)
        T.put((y > 62) & (st > .62), SEA, 5.8)
        T.put((y > 62) & (st > .62) & (np.roll(st, -1, 0) <= .62), SEA, 3.8)


def edge(points, t):
    """A broken line through (t, value) points: the rock's outline."""
    return np.interp(t, [p[0] for p in points], [p[1] for p in points])


TOP = ((37, 54), (38, 52), (39, 50.6), (42, 50), (52, 49.4), (57, 49), (60, 48.4), (63, 47))
SHORE = ((49, 39.6), (51, 38), (54, 37.6), (55, 42), (57, 42.6), (58, 45.6), (62, 47), (63, 50.6), (67, 51.6), (68, 55), (73, 56.6))      # row: column


def rock(T, up):
    """One great smooth back of granite that fills the corner: broad flat planes in the sun, a shaded edge above the tide's dark line, a long grey crack, a little lichen."""
    y = YY + up
    w = XX - edge(SHORE, y)
    T.put((y > 56) & (w < 0) & (w > -3.4) & (y < 73), SEA, 3)      # its foot goes on under the water
    on = (y >= edge(TOP, XX)) & (w >= 0)
    a = 53 - .12 * (XX - 44) + .8 * np.sin(XX * .4)
    b = 61.4 - .26 * (XX - 48) + .7 * np.sin(XX * .5 + 1)
    s = np.where(y < a, 7, np.where(y < b, 6.2, 5.4)) - 1.1 * (w < 4 + (y - 50) * .12) + .5 * (vn(XX * .36, y * 1.1, 2.6, 8) > .62)
    T.put(on, ROCK, whole(np.where(y < edge(TOP, XX) + 1, 8, s), 2))
    li = vn(XX * .8, y * 1.2, 2.1, 77)
    T.put(on & (li > .74) & (w > 7) & (y > edge(TOP, XX) + 2) & ((XX > 54) | (y > 55)), 'sv_birchgold', whole(4.4 + 1.2 * (li > .82), 1))
    T.put(on & (np.abs(y - b) < .5) & (XX > 49), 'sv_steel', 4.8)
    T.put(on & (w < 1.3) & (y > 49), 'sv_steel', 2.6)
    T.put(on & (w >= 1.3) & (w < 2.4) & (y > 50), ROCK, 3.6)


def things(T, up):
    """The basket with a cloth and a loaf."""
    # where the friend stands: a deeper rock behind her bare legs, her shadow under the shoes
    T.sprite(['yxxxxxxy.', 'yxxxxxxy.', 'yxxxxxxy.', '.........', '.zzzzzzz.', '....yyyy.'], 46, 56 - up, {'x': (ROCK, 4.4), 'y': (ROCK, 6), 'z': (ROCK, 3.6)})
    T.sprite(['..bbB.', 'uuuuuu', 'oOoOoO', 'OoOoOo', 'oooooo'], 52, 61 - up, {'o': ('sv_honeywood', 4.6), 'O': ('sv_honeywood', 3.4), 'u': ('sv_cloth_white', 8), 'b': ('sv_bun', 5), 'B': ('sv_bun', 3.6)})


# ---- the two in the water: heads of nine columns, seen from the front with the face for us, and half from the side with the one for the friends
def look(skin, hair, shirt, brow, sleeve):
    r, k = skin
    return {'s': skin, 'S': (r, k - 1), 'D': (r, k - 1.9), 'l': (r, k + .9), 'R': ('sv_coral', 5.4), 'o': ('sv_cloth_white', 8.6), 'e': ('sv_hair', .4), 'k': (r, k - 3.7), 'M': (r, k - 3.7),
            'h': hair, 'H': (hair[0], hair[1] + 1.1), 'r': (hair[0], brow), 'c': shirt, 'x': shirt, 'C': (shirt[0], shirt[1] - 1.3), 'N': (shirt[0], shirt[1] + sleeve), 'w': ('sv_cloth_white', 8), 'n': (shirt[0], shirt[1] - 1.3), 'm': (shirt[0], shirt[1] - 1.3)}


SUIT = 'sv_mulberry', 4
W1 = look(('sv_skinolive', 5.4), ('sv_hair', 3.4), ('sv_boatblue', 1.3), 3.6, 1.8)
W2 = look(('sv_skinlight', 6.2), ('sv_bun', 4.6), SUIT, 3, 1.6)
# cold, not fear: a flat wet fringe with one short tuft, level brows, eyes of the usual size, a rosy nose and cheeks, teeth clenched in a mouth of four columns that chatters by one
BRR = {'him': ['......h..', '.hhhhhhh.', 'hhhhhhhhh', 'hhhsssssh', 'hsssssssh', 'srrsssrrs', 'sssssssss', 'ssesssess', 'ssesSsess', 'hRssRssRh', 'hsMooMssh', 'hsssssssh', '.hhhhhhh.'],
       'her': ['......h...', '.hhhhhhh..', 'hhhhhhhhh.', 'hhhssssshh', 'hssssssshh', 'hrrsssrrhh', 'hssssssshh', 'hsessseshh', 'hsesSseshH', 'hRssRssRHh', 'hsMooMssHh', 'hsssssss.h', '.sssssss.h']}
SUN = {'him': ['..hhhhh..', '.hhHhhhh.', 'hhhhhssss', 'hhhssssss', 'hhsssesse', 'hhsssesse', 'hhsssssssS', 'hhssssss.', '.hsskssk.', '.hhsskks.', '.hhhhhh..', '...sss...'],
       'her': ['..hhhhh..', '.hhHhhhh.', 'hhhhhssss', 'hhhssssss', 'hhsssesse', 'hhsssesse', 'hhsssssssS', 'Hhssssss.', 'hhsskssk.', 'Hh.sskks.', 'hh.ssss..', 'h..sss...']}
# calling, and a little too proud of it: the eyes open, a broad closed smile; his chin is up, her head level, for she calls to two
PROUD = {'him': ['.hhhhh...', 'hhHhhhh..', 'hhhhsssss', 'hhhssesse', 'hhsssesse', 'hhsssssssS', 'hhsssssss', '.hskssssk', '.hhskkkk.', '.hhhhhh..', '...sss...', '...sss...'],
         'her': ['..hhhhh..', '.hhHhhhh.', 'hhhhhssss', 'hhhssssss', 'hhsssesse', 'hhsssesse', 'hhsssssssS', 'Hhsssssss', 'hhskssssk', 'Hh.skkkk.', 'hh.ssss..', 'h..sss...']}
# he hugs himself: shoulders up, two level forearms one above the other, each hand flat on the other upper arm, her forearms bare from the elbow; under them the shirt goes on to the waist, where the water begins
HUG = {'him': ['.N.........N.', 'NNm.......mNN', 'NNmmmmmmmmmNN', 'NNNmmmmmmmNNN', 'NNNwwwwwwwNNN', 'NNNNNNNNNNllN', 'NNNNNNNNNNllN', 'NmmmmmmmmmmNN', 'NllNNNNNNNNNN', 'NllNNNNNNNNNN', '..mmmmmmmmm..', '..wwwwwwwww..', '..ccccccccc..'],
       'her': ['.c.........c.', 'ccm.......mcc', 'ccmmmmmmmmmcc', 'cccmmmmmmmccc', 'ccccccxcccccc', 'cccsssssssllc', 'cccSSSSSSSllc', 'ccccccxcccccc', 'cllsssssssccc', 'cllSSSSSSSccc', '..ccccccccc..', '..ccccccccc..', '..ccccccccc..']}
EASY = {'him': ['.....ccccc.....', '...NccccccNN...', '..NNwwwwwwwNN..', '..NNcccccccNN..', '..NNwwwwwwwNN..', '..NCcccccccCN..', '..NCwwwwwwwCN..', '..NCcccccccCN..', '..NCwwwwwwwCN..', '..NCcccccccCN..'],
        'her': ['.....sssss.....', '...cccsssccc...', '..ccccccccccc..', '..ccCcccccCcc..', '..ccCcccccCcc..', '..CCCcccccCCC..', '..ssCcccccCss..', '..ssCcccccCss..', '..sDCcccccCDs..', '..sD.ccccc.Ds..']}
# hands on the hips, the chest out by a column toward the rock; the last row shows only when the body rises
CHEST = {'him': ['.....ccccc.....', '....ccccccc....', '...wwwwwwwww...', '...ccccccccc...', '...wwwwwwwwww..', '...cccccccccc..', '...wwwwwwwww...', '...ccccccccc...', '...wwwwwwwww...', '...ccccccccc...', '...wwwwwwwww...'],
         'her': ['.....sssss.....', '....csssssc....', '...ccccccccc...', '...ccccccccc...', '...cccccccccc..', '...cccccccccc..', '...ccccccccc...', '...ccccccccc...', '...ccccccccc...', '...ccccccccc...', '...ccccccccc...']}
# one arm, out and down from the shoulder to a clear elbow and back in to the hand at the waist, clear sea inside the bend: S the sleeve, B the bare or sleeved forearm
ARM = ['SS.....', 'SSSS...', '..SSSS.', '....SSS', '....SSS', '...BBB.', 'llBBB..', 'll.....']


def swimmer(T, who, x, y, state, p=0, alone=True):
    w, d = (W1, p % 2) if who == 'him' else (W2, int(p in HER_SHAKES))
    if state == 'brr':                              # the whole figure shakes, one column to and fro; the marks beside it stand still
        for side, reach in ((-1, 8), (1, 9)):
            if side > 0 or alone:                   # side by side, the two share the marks between them
                for i, j in ((0, -13), (1, -12), (1, -11), (1, -8), (1, -7), (0, -6)):
                    T.dot(x + side * (reach + i), y + j, SEA, 8.6)
        x += d
    # the rest of the body stands on the ground: a dim shape in the clear water
    for j in range(1, 11):
        for i in range(-4, 4):
            if j < 4 or i not in (-1, 0):
                T.dot(x + i + (j // 2) % 2, y + j, SEA, 3.4 + .1 * j)
    if state == 'brr':
        T.sprite(HUG[who], x - 6, y - 1, w)
        T.sprite([r.replace('MooMs', ('MooMs', 'sMooM')[p % 2]) for r in BRR[who]], x - 4, y - 10, w)
    elif state == 'sun':
        T.sprite(EASY[who], x - 7, y - 1, w)
        T.sprite(SUN[who], x - 4, y - 10 + (who == 'him' and p in HE_NODS), w)
    else:                                           # hands on hips, now and then the whole body one row higher: look at me!
        rise = int(p in RISES)
        T.sprite(CHEST[who][:10 + rise], x - 7, y - 1, w)
        k = {'S': w['N'] if who == 'him' else w['c'], 'B': w['N'] if who == 'him' else w['s'], 'l': w['l']}
        for side in (0, 1):
            T.sprite(ARM, x + 4 if side else x - 10, y - 2 - rise, k, flip=not side)
        T.sprite(PROUD[who], x - 4, y - 10 - rise, w)
    ring(T, x, y, 9)


def ring(T, x, y, r):
    """The water closing round a body: a broken pale line and a darker one under it."""
    T.put((YY >= y) & (YY <= y + 1) & (np.abs(XX - x) <= r - 1), SEA, 4.6)
    for i in range(-r, r + 1):
        if (i * 7 + x) % 5:
            T.dot(x + i, y, SEA, 7)
        if abs(i) < r - 2 and (i * 3 + x) % 4:
            T.dot(x + i, y + 1, SEA, 3.6)


# ---- the friends on the rock. a: the near arm, A: its hand
def small(skin, hair, top, legs):
    d = lambda a, b: (a[0], a[1] + b)
    return {'h': hair, 'H': d(hair, -1), 's': skin, 'S': d(skin, -1), 'a': d(skin, -.8), 'A': d(skin, .6), 'e': ('sv_hair', 0), 'k': d(skin, -2.6), 'n': d(skin, -.5), 'c': top, 'C': d(top, -1.2), 'm': d(top, -1.2), 't': legs, 'T': d(legs, -1.2)}


F2 = small(('sv_skinlight', 6), ('sv_bun', 4.4), SUIT, (SUIT[0], SUIT[1] - .4))
F3 = {**small(('sv_skinlight', 5.8), ('sv_greyboard', 8.4), ('sv_birchgold', 3.4), ('sv_boatblue', 5)), 'k': ('sv_skinlight', 3.4), 'o': ('sv_birchgold', 1.6)}
TAN = ('sv_skincoffee', 7.2)
F4 = {**small(TAN, ('sv_hair', 1.6), ('sv_cloth_yellow', 6.2), ('sv_boatblue', 4.4)), 'k': ('sv_skincoffee', 5.8), 'b': ('sv_boatblue', 1.2), 'n': ('sv_skincoffee', 6.1), 'a': TAN, 'A': ('sv_skincoffee', 8.4), 'S': TAN, 'L': ('sv_skincoffee', 8.2), 'H': ('sv_hair', 3)}
# the fair woman, thirty, in the proportions of her friend: a ponytail to the shoulder, a neck of two rows, a waist, the legs longer than the upper body; the wine-red swim suit with short legs and sleeves all through
HERHEAD = ['...hhh...', '..hhhhhh.', '..ssshhh.', '..sessHhh', '.nsssks.hh'[:9], '..skks.hh', '...sss.Hh', '....nn.hh', '....nn..h']
BODY = ['..ccccc..', '.cccccCC.', '.c.ccC.C.', '.a.ccC.a.', '.a.ccC.a.', '.atttTTa.', '.AtttTTA.', '..tt.TT..', '..ss.SS..', '..ss.SS..', '..ss.SS..', '..ss.SS..']
STEPS = BODY[:7] + ['..tt.TT..', '..ss.SS..', '..ss..SS.', '.ss...SS.', '......SS.']
RUNS = ['..ccccc...', '.CccccCC..', 'aa.ccC.aa.', 'A..ccC..A.', '...ccC....', '..tttTT...', '.ttttTTT..', '.ss...TSS.', '.ss.....SS', 'sss......S']
MANHEAD = ['..hhhh..', '.hhhhhh.', '.ssssHh.', '.essesh.', 'nsssssS.', '.kssksS.', '.hkkshh.', '..hhh...']
# a green shirt
# both arms folded across his shirt, a hand at either side
MANBODY = ['...cccc...', '..cccccC..', '..cccccC..', '.CCcccCC..', '.CAAcaaC..', '.aaaaAAC..', '..CCCCC...', '..CttttT..', '...tttT...', '...ttTT...', '...tt.T...', '...s..S...', '..ss.SS...']
# the friend, a grown woman as tall as the other one: black hair in one round high bun, a free brow under it, a neck of two rows. Turned to the old man, or mirrored to the water: one eye, the tip of the nose, a small closed smile, one corner up, or a broad one, both corners up
TURNED = ['.Hh....', 'hhhh...', '.hhhhh.', '.hsssL.', '.hsseL.']
NECK = ['..sss..', '..nn...', '..nn...']
FRIEND = {'small': TURNED + ['.sksssL', '.sskks.'] + NECK, 'broad': TURNED + ['.sksskL', '.sskks.'] + NECK}
# slim, the legs longer than the upper body; her arms hang, the hands at mid-thigh where the shorts end, or are folded like his
STANDS = {'hang': ['.ccccc.', 'cccccCC', 'acccCCa', 'a.ccC.a', 'a.ccC.a', 'atttTTa', 'AtttTTA', 'Att.TTA'], 'fold': ['.ccccc.', 'cccccCC', 'cAAcaaC', 'aaaaAAa', '..ccC..', '.tttTT.', '.tttTT.', '.tt.TT.']}
LEGS = ['.ss.ss.'] * 5 + ['bbb.bbb']


# the leap: the front leg bent at the knee, the back leg trailing, arms out, the ponytail flying
LEAPS = ['......hhhh........', '.....hhhhhh..hh...', '.....ssshhhhhhhh..', '.....sesshh.......', '....nssssHh.......', '.....kssshh.......', '.....skks.........', '......sss.........', 'A.....cccs....AA..', 'AAaa.cccccCa.aa...', '..aammccccmmaa....', '......cccc........', '......cccC........', '...ttttccTT.......', '..tttttt.TTT......', '..ss......TTS.....', '..ss........SS....', '..ss.........SS...', '.sss..........S...']
FLIES = ['......hhhhh.........', '.....hhhhhhh........', '.....hhhhhhhh.hhh...', '.....sssshhhhhhhhh..', '.....sesshhh...hh...', '.....sesshhh........', '....nsssssHh........', '.....kssshh.........', '.....skks...........', '......ssss..........', 'A.....cccss....AA...', 'AAaa.ccccccCa.aaa...', '.aaammccccmmaaaa....', '......ccccc.........', '......ccccC.........', '......ccccC.........', '...tttttccTTT.......', '..tttttttTTTTT......', '..ss.......TTTS.....', '..ss.........SSS....', '..ss...........SS...', '.sss............S...']


def drops(T, x, y, pts, step=9):
    for i, j in pts:
        T.dot(x + i, y + j, SEA, step)


def splash(T, x, y, late):
    """A low round crown of water that falls back into a ring."""
    r = np.hypot((XX + .5 - x) / 10, (YY - y) / 7.5)
    if not late:
        rag = vn(XX * 1.3, YY * .5, 1.7, 5)
        T.put((r < .48 + .7 * rag) & (YY <= y), SEA, whole(5.8 + 3 * np.abs(rag - .35) + 1.6 * (r > .72), 1))
        drops(T, x, y, ((-11, -5), (-9, -8), (-5, -10), (-1, -11), (4, -10), (8, -8), (8, -5), (-12, -2), (10, -2)))
    r = np.hypot((XX + .5 - x) / 11.5, (YY - y - 1) / 2.6)
    T.put((r > .72) & (r < 1.1) & ((YY > y) | late), SEA, 7.6)
    if late:
        T.sprite(BRR['her'][:8], x - 4, y - 1, W2)
        drops(T, x, y, ((-10, -3), (-7, -5), (9, -5), (11, -3), (-7, -2), (8, -1)), 8)


def friends(T, p, up):
    she = at_pose(HERS, p)
    # his shadow on the rock, so that light feet stand off it
    T.sprite(['.xxxxxx.', '..xxxxxx'], 56, 51 - up, {'x': (ROCK, 4)})
    T.sprite(['.' + r + '.' for r in MANHEAD] + MANBODY, 55, 50 - up, F3)
    # the friend a step in front of them, between the two
    mood = at_pose(SHE_LOOKS, p)
    body = ['.ccccc.'] * (p in SHE_LAUGHS) + STANDS['fold' if mood == 'knows' else 'hang'] + LEGS
    T.sprite(body, 46, 54 - up, F4)
    T.sprite(FRIEND['broad' if mood == 'knows' else 'small'], 46, 54 - up - len(body), F4, flip=mood == 'water')
    if she in ('talks', 'looks', 'steps'):          # she talks with the two others, looks out to the one who calls, steps to the edge
        body = STEPS if she == 'steps' else BODY
        T.sprite(body, 36, 52 - up, F2)
        T.sprite(HERHEAD, 36, 40 - up, F2, flip=she == 'talks')
    elif she == 'runs':
        T.sprite(HERHEAD + RUNS, 33, 50 - up, F2)


def scene(p, art):
    up = UP[art]
    y = WATER - up
    T = Tones()
    ground(T, up)
    rock(T, up)
    she = at_pose(HERS, p)
    things(T, up)
    friends(T, p, up)
    if she == 'leaps':
        T.sprite(LEAPS, 27, 47 - up, F2)
    elif she == 'flies':
        T.sprite(FLIES, 23, 51 - up, F2)
    elif she in ('splash', 'rings'):
        splash(T, HER + (2 if she == 'splash' else 1), y, she == 'rings')
    elif she in ('brr', 'sun', 'call'):
        swimmer(T, 'her', HER - (she != 'brr'), y, she, p, at_pose(HIS, p) != 'brr')
    elif she == 'swims':                            # to the right, one bent arm in front on the water
        T.sprite(['....ccccccc.......', '..ccccccccccCss...', '.CccccccccCCssssll'], 20, y - 1, W2)
        T.sprite(SUN['her'][:11], 24, y - 4, W2)
        ring(T, 28, y, 9)
    swimmer(T, 'him', at_pose(HIM, p), y, at_pose(HIS, p), p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lovely once you are in')


if __name__ == '__main__':
    skies = {'the clear sky': [(y, pk.shade(SKY, s)) for y, s in ((0, .5), (12, .8), (25, 1.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
