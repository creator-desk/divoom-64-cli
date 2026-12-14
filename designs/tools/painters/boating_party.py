"""boating-party: Luncheon of the Boating Party, in Artists III: Summer Light.

After Pierre-Auguste Renoir, Luncheon of the Boating Party (1880-81), drawn by us from the
painting's composition: never copied, traced or sampled.

The picture. Friends at lunch on a balcony over the Seine, under a red-and-white striped awning
whose scalloped edge runs across the top. Through the gaps between them the river and the trees
on the far bank shine green and silver, with a sail going by. At the front left a young woman in
a hat heaped with red flowers holds up a small dog on the table; the table's white cloth, its
bottles, glasses and bowl of fruit catch the light in the lower left. Behind her a man in a white
sleeveless vest and a straw boater leans back against the railing, and a woman in a dark hat
leans over it beside him. In the middle a man in a bowler sits with his back to us, and a woman
behind him drinks from a glass. At the right a man in a white vest and boater sits astride a
chair, turned to a young woman who leans on the table with her chin in her hand, a man in a
brown hat bent over her. Everything is soft, feathery strokes of warm and close tones, the
shadows blue and violet, the faces a few warm touches, with no outlines.

Face and art. The art version has the composition in its true place. On the face the awning is a
band across the top, deeper at the side columns, and the far bank and the river light behind the
clock are pale, calm and still; the party stands lower and closer, the man at the rail in the
left column.

The loop, 48 frames at 200 ms, on the shared three-frame beat. Frame 0 is the painting. The
sail glides along the river behind the friends, in and out of the gaps between them. A breeze
stirs the awning's scallops; the young woman lifts the dog's paw so that it waves; the woman in
the middle raises her glass and it catches the light; the man at the rail turns his head and
laughs; the light on the river swells slowly. Then everything settles back to where it began.
"""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm, ease, swell  # noqa: E402

SLUG = 'boating-party'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 9, 15, 21, 27, 33, 39, 45)
META = {"title": "Luncheon of the Boating Party", "category": "creative",
        "description": "After Pierre-Auguste Renoir, Luncheon of the Boating Party (1880–81). Under the striped "
                       "awning the friends laugh and raise a glass, the little dog waves a paw, and a sail glides by "
                       "on the river. #renoir #art #pixelart"}

pk.register_ramps({
    'pt_bp_red': pk.make_ramp(['#4C1418', '#8C2424', '#C4402E', '#E8704C', '#FAB08C']),
    'pt_bp_cloth': pk.make_ramp(['#3C4468', '#6C7CA4', '#A8B4D0', '#E0E4EC', '#FFFCF2']),
    'pt_bp_river': pk.make_ramp(['#24444C', '#3E6E78', '#6E9EA0', '#A8CCC0', '#E8F4E6']),
    'pt_bp_leaf': pk.make_ramp(['#142A20', '#2A4A2C', '#527438', '#8CA65A', '#CCD89C']),
    'pt_bp_skin': pk.make_ramp(['#4C2420', '#8C4C3C', '#C8805E', '#EEB48E', '#FFE2C6']),
    'pt_bp_navy': pk.make_ramp(['#0E1026', '#1E2448', '#303E6C', '#526894', '#90A4C4']),
    'pt_bp_straw': pk.make_ramp(['#3C2814', '#7C5828', '#BC9450', '#E4C684', '#FFF2C8']),
    'pt_bp_brown': pk.make_ramp(['#180E0C', '#382018', '#64402A', '#9A6C48', '#D0A87C']),
    'pt_bp_wine': pk.make_ramp(['#1C0C1C', '#3C1830', '#6C2C48', '#A04C64', '#D88C94']),
})
RED, CLOTH, RIVER, LEAF, SKIN, NAVY, STRAW, BROWN, WINE = (
    'pt_bp_' + s for s in ('red', 'cloth', 'river', 'leaf', 'skin', 'navy', 'straw', 'brown', 'wine'))


# ---- time: everything moves on the shared three-frame beat, two frames that may change and one that holds

def pose(k):
    """Frame k's place on the beat, 0 to 32: it steps on two frames of every three."""
    return k // 3 * 2 + min(k % 3, 1)


def beat(k):
    """Frame k's time on the beat, 0 to 48."""
    return 1.5 * pose(k)


def breeze(t):
    return swell(t, 4, 12, 24, 34)


def paw(t):
    """How high the dog's paw is lifted: up, a little wave, down."""
    return swell(t, 9, 12, 21, 24)


def toast(t):
    """How far the glass is raised, and how much it shines."""
    return swell(t, 15, 21, 27, 33)


def laugh(t):
    return swell(t, 22, 25, 34, 37)


# ---- Renoir's strokes: soft, feathery, curving dabs over the whole panel, fixed in place

@functools.lru_cache(None)
def feather():
    area = [(x, y) for y in range(N) for x in range(N)]
    cut = pk.strokes(pk.lanes(area, angle), (2, 4), 17)
    return {q: noise(s, 0, 19) - 0.5 for q, s in cut.items()}


def angle(x, y):
    return -0.75 + 0.45 * math.sin(x / 9.0 + y / 13.0)


def soften(f, keep, w=0.3):
    """Renoir's soft edges: each pixel takes a share of the two beside it along its stroke, so that
    shapes melt into each other with no outline. Pixels in `keep` (faces, glints) stay crisp."""
    out = {}
    for (x, y), c in f.items():
        if (x, y) in keep:
            out[(x, y)] = c
            continue
        a = angle(x, y)
        dx, dy = round(math.cos(a)), round(math.sin(a))
        p, q = f.get((x + dx, y + dy), c), f.get((x - dx, y - dy), c)
        out[(x, y)] = mix(c, mix(p, q, 0.5), w)
    return out


def tone(ramp, step, x, y, amp=0.9):
    """A ramp's colour at a step, moved up or down a little by the stroke the pixel belongs to."""
    return pt(ramp, round(2 * (step + amp * feather().get((x, y), 0.0))) / 2)


# ---- where things are

class Place:
    """Anchors are each figure's top left. The face is the art version lowered, with a few moved."""
    ART = {'rail_man': (0, 9), 'louise': (13, 16), 'back': (52, 11), 'back2': (58, 15), 'maggiolo': (44, 14),
           'ellen': (30, 17), 'barbier': (21, 24), 'angele': (37, 32), 'caille': (49, 33), 'aline': (1, 28),
           'dog': (15, 41), 'jeanne': (57, 24)}
    FACE = {'rail_man': (-2, 18), 'louise': (13, 25), 'back': (55, 18), 'back2': (59, 23), 'maggiolo': (44, 25),
            'ellen': (30, 27), 'barbier': (21, 33), 'angele': (37, 39), 'caille': (49, 40), 'aline': (1, 35),
            'dog': (15, 47), 'jeanne': (57, 32)}

    def __init__(self, art):
        self.art = art
        self.at = dict(self.ART if art else self.FACE)
        if art:
            self.edge = lambda x: 7.4 + 2.2 * ((x - 31.5) / 31.5) ** 2   # the awning's lowest row
            self.trees = lambda x: 10.5 + 1.8 * math.sin(x / 5.3 + 1) + 1.2 * math.sin(x / 2.7)
            self.water = 20
            self.rail = ((-1, 31), (44, 25))
            self.sail_y = 25
            self.table = 46
        else:
            self.edge = lambda x: 2.3 + 7.0 * max(0.0, (abs(x - 31.5) - 18) / 13.5) ** 1.3
            self.trees = lambda x: 10.0 + 1.4 * math.sin(x / 5.3 + 1) + 0.9 * math.sin(x / 2.7)
            self.water = 22
            self.rail = ((-1, 40), (44, 34))
            self.sail_y = 32
            self.table = 53


PLACES = {art: Place(art) for art in (False, True)}


# ---- the awning: red and white stripes, a scalloped edge that stirs in the breeze

def awning(pl, t):
    f = {}
    period = 8
    lift = breeze(t)
    for x in range(N):
        e = pl.edge(x)
        for y in range(N):
            if y > e + 2.5:
                break
            u = x + 0.06 * (y - 4) * (x - 31.5) / 31.5 * 4
            stripe = int(math.floor(u / (period / 2))) % 2
            inside = y <= e
            if not inside:
                # the scallops: one per stripe, round at the bottom, stirring in turn
                cx = (math.floor(u / (period / 2)) + 0.5) * period / 2
                i = math.floor(u / (period / 2))
                stir = lift * (0.5 + 0.5 * math.sin(i * 1.3 - t / 3.0))
                depth = 2.2 - 0.9 * round(2 * stir) / 2
                if abs(u - cx) > 2.0 * math.sqrt(max(0.0, 1 - ((y - e) / depth) ** 2)) + 0.3:
                    continue
            near = (y - 0.0) / max(1.0, e)
            if stripe:
                c = tone(CLOTH, 8.2 + 1.0 * near - (1.4 if y > e - 0.5 else 0), x, y, 0.7)
                c = mix(c, '#F8D8B4', 0.25)
            else:
                c = tone(RED, 4.8 + 1.4 * near - (1.0 if y > e - 0.5 else 0), x, y, 0.8)
            f[(x, y)] = c
    return f


# ---- the far bank and the river

TOUCHES = pk.touches([(x, y) for y in range(N) for x in range(N)], (3, 7), 31)


def bank(pl, t, slide):
    f = {}
    swell_t = 0.35 + 0.65 * swell(t, 4, 16, 28, 44)
    for y in range(N):
        for x in range(N):
            top = pl.trees(x)
            calm = not pl.art and 13 <= x <= 50
            if y < top:
                # the hazy summer sky above the trees
                f[(x, y)] = tone(CLOTH, 9.0 - 0.08 * y, x, y, 0.5)
                f[(x, y)] = mix(f[(x, y)], '#F4ECC8', 0.35)
            elif y < pl.water:
                # trees in summer green, silver where the light catches them
                g = noise(x // 3, (y + x // 2) // 3, 23)
                d = (y - top) / max(1.0, pl.water - top)
                step = 7.2 - 2.4 * d + 1.6 * (g - 0.5) + (1.0 if y - top < 1.5 else 0)
                if calm:
                    step = max(7.6, 8.4 - 0.8 * d + 0.9 * (g - 0.5))
                c = tone(LEAF, step, x, y, 0.3 if calm else 0.7)
                f[(x, y)] = mix(c, '#E8EEDC', 0.3 if calm else 0.1)
            else:
                # the river: broken level touches of silver, blue and the far bank's green
                d = y - pl.water
                n = TOUCHES[(x, y)]
                g = noise(n, 1, 29)
                step = 8.0 - 0.2 * d + 1.6 * (g - 0.5)
                wave = 0.5 + 0.5 * math.cos(2 * math.pi * (x / 37.0 - y / 9.0 - t / 48.0))
                step += 1.4 * swell_t * (wave - 0.5)
                if calm:
                    step = max(step, 7.4)
                c = pt(RIVER, round(2 * step) / 2)
                if d < 3 and noise(n, 2, 29) < 0.6:
                    c = mix(c, pt(LEAF, 5.6 if not calm else 7.6), 0.45 - 0.12 * d)     # the trees' reflection
                elif g > 0.82:
                    c = mix(c, '#FFF8E0', 0.5)                                      # a fleck of sun
                f[(x, y)] = c
    for x0 in (slide, slide + 32):
        sail(f, pl, (x0 % 64))
    return f


SAIL = ['..w.',
        '.wwv',
        '.wwv',
        'wwwv',
        'bbbb']


def sail(f, pl, x0):
    """A small white sail with its hull: x0 its left column, on a ring the width of the panel."""
    c = {'w': '#FFFCF0', 'v': '#C8D0DC', 'b': '#6C4C3C'}
    for j, row in enumerate(SAIL):
        for i, ch in enumerate(row):
            if ch in c:
                f[((x0 + i) % 64, pl.sail_y - len(SAIL) + 1 + j)] = c[ch]


# ---- people: sprites in letters, each letter a ramp and a step; the strokes run over them

CRISP = set()      # the pixels of faces in the picture being painted, which soften() leaves alone


def figure(rows, legend, x0, y0):
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                x, y = x0 + i, y0 + j
                if 0 <= x < N and 0 <= y < N:
                    if ch in 'sScqo':
                        CRISP.add((x, y))
                    v = legend[ch]
                    out[(x, y)] = v if isinstance(v, str) else tone(*v[:2], x, y, v[2] if len(v) > 2 else 0.6)
    return out


# Shared letters: s lit skin, S skin in shade, c a warm cheek, q a mouth, o a laughing mouth, h hair,
# H hair in shade, w and W white cloth lit and in blue shade, y and Y straw lit and shaded, b a hat's
# band, r and R red flowers, f a pale flower, a and A brown arms lit and shaded, l a white frill.
COMMON = {'s': (SKIN, 7.8, 0.3), 'S': (SKIN, 6.0, 0.3), 'c': mix('#F4BC94', '#E88870', 0.35), 'q': (SKIN, 4.6, 0.2),
          'o': (WINE, 4.0, 0.2), 'h': (BROWN, 3.2, 0.5), 'H': (BROWN, 2.0, 0.4), 'w': (CLOTH, 9.2, 0.5),
          'W': (CLOTH, 6.8, 0.6), 'y': (STRAW, 8.4, 0.5), 'Y': (STRAW, 6.2, 0.4), 'b': (RED, 2.8, 0.3),
          'r': (RED, 5.4, 0.6), 'R': (RED, 3.4, 0.4), 'f': (STRAW, 9.4, 0.3), 'a': (SKIN, 6.4, 0.4),
          'A': (SKIN, 4.6, 0.4), 'l': (CLOTH, 9.0, 0.4), 'g': (LEAF, 5.0, 0.4)}

# The man at the rail: straw boater, white sleeveless vest, brown arms back along the rail.
RAIL_MAN = ['....yyyyy....',
            '...yyYYyyy...',
            '...bbbbbbb...',
            '.YYyyyyyyyyY.',
            '....hHsssh...',
            '....hssssS...',
            '....hscssS...',
            '.....sqqS....',
            '.....SsSS....',
            '......AA.....',
            '...aaWwwAa...',
            '..aawwwwwWAa.',
            '.aaAwwwwwWWAa',
            '.aA.wwwwwWW.A',
            'aa..wwwwwWW.A',
            'a...WwwwwWW.A',
            'a...WwwwwWW.A',
            'a...WwwwwWWAA',
            'aA..WwwwwWW..',
            'A...BBBBBBB..',
            '....BBBBBBB..',
            '....BBBBBBB..',
            '....BBBBBBB..',
            '....BBBBBBB..']
# His head turned to the party, then laughing.
RAIL_TURN = ['.....yyyyy...',
             '....yyYYyyy..',
             '....bbbbbbb..',
             '..YYyyyyyyyY.',
             '.....hhsssc..',
             '.....hsssss..',
             '.....hsscss..',
             '......SsqqS..',
             '......SsSS...',
             '......AA.....']
RAIL_LAUGH = ['.....yyyyy...',
              '....yyYYyyy..',
              '....bbbbbbb..',
              '..YYyyyyyyyY.',
              '.....hhsssc..',
              '.....hsssss..',
              '.....hsscss..',
              '......SoooS..',
              '......SsSS...',
              '......AA.....']
RAIL_L = {'B': (NAVY, 3.0, 0.6)}


def rail_man(pl, t):
    x0, y0 = pl.at['rail_man']
    f = figure(RAIL_MAN, COMMON | RAIL_L, x0, y0)
    g = laugh(t)
    if g > 0.25:
        head = RAIL_LAUGH if g > 0.75 else RAIL_TURN
        for j in range(len(head)):
            for i in range(13):
                f.pop((x0 + i, y0 + j), None)
        f.update(figure(head, COMMON | RAIL_L, x0, y0))
    return f


# The woman leaning on the rail, half turned away: a dark hat with a red flower, a dark dress.
LOUISE = ['...kkkk...',
          '..kkkrRk..',
          '.kkkkkkkkk',
          '..hhhhsS..',
          '..hhhhss..',
          '..HhhhSs..',
          '...HhSS...',
          '..ddddd...',
          '.dddDddddd',
          'dddDDdddAa',
          'ddDDdddddA',
          'dddDdddddd',
          'ddDDdddddd',
          'dddDdddddd',
          'ddDddddddd',
          'dddDdddddd']
LOUISE_L = {'k': (WINE, 2.0, 0.4), 'd': (BROWN, 3.4, 0.8), 'D': (BROWN, 2.2, 0.5)}

# The man in the bowler, seen from behind.
BARBIER = ['...kkkk...',
           '..kkKkkk..',
           '.kkkkkkkkk',
           '..hhhhhh..',
           '..hhhhhS..',
           '...HSSS...',
           '..ddddddd.',
           '.dddddDddd',
           'ddDdddDddd',
           'dDDdddDddd',
           'ddDddDDddd',
           'dDDddDdddd',
           'ddDdddDddd',
           'dDDdddDddd',
           'ddDdddDddd',
           'ddDdddDddd',
           'ddDdddDddd',
           'ddDdddDddd',
           'ddDdddDddd']
BARBIER_L = {'k': (BROWN, 1.6, 0.4), 'K': (BROWN, 3.0, 0.3), 'h': (BROWN, 2.8, 0.5),
             'd': (BROWN, 4.8, 0.9), 'D': (BROWN, 3.4, 0.6)}

# The woman drinking, her glass at her lips; the glass and her hand are drawn apart.
ELLEN = ['...kkkk....',
         '..kkkrRkk..',
         '.kkkkkkkkk.',
         '..hhsssS...',
         '..hssssS...',
         '..hscsSS...',
         '...sSSq....',
         '....SS.....',
         '...dllld...',
         '..dddlldd..',
         '.ddddldddd.',
         '.dddDddddd.',
         'ddddDdddddd',
         'dddDDdddddd',
         'ddddDdddddd',
         'dddDDdddddd']
ELLEN_L = {'k': (NAVY, 2.0, 0.4), 'd': (NAVY, 4.8, 0.8), 'D': (NAVY, 3.4, 0.5)}


def ellen(pl, t):
    x0, y0 = pl.at['ellen']
    f = figure(ELLEN, COMMON | ELLEN_L, x0, y0)
    up = toast(t)
    lift = round(3 * up)
    # the glass: at her lips in the painting, raised in a toast, where it catches the light
    gx, gy = x0 + 7, y0 + 4 - lift
    f[(gx, gy)] = mix(pt(CLOTH, 9.0), '#FFFFFF', up)
    f[(gx + 1, gy)] = mix(pt(CLOTH, 6.6), '#FFF6D8', up)
    f[(gx, gy + 1)] = mix('#D8A050', '#FFE48C', up)
    f[(gx + 1, gy + 1)] = mix('#B07838', '#F8C860', up)
    f[(gx, gy + 2)] = mix(pt(CLOTH, 7.6), '#FFFCF0', 0.6 * up)
    for q in ((gx, gy), (gx + 1, gy), (gx, gy + 1), (gx + 1, gy + 1), (gx, gy + 2)):
        CRISP.add(q)
    # her hand under it and her forearm down to her side
    for j in range(gy + 3, y0 + 11):
        f[(gx + 1, j)] = tone(SKIN, 6.8 if j == gy + 3 else 5.8, gx + 1, j, 0.3)
    f[(gx, y0 + 11)] = tone(SKIN, 5.4, gx, y0 + 11, 0.3)
    return f


# The man in a straw hat who bends over the young woman, facing left, in a pale shirt.
MAGGIOLO = ['...yyyy..',
            '..yyYYyy.',
            '..bbbbbb.',
            'YyyyyyyyY',
            '..cssshh.',
            '..sssshh.',
            '.qsssSh..',
            '..sSSS...',
            '...SSS...',
            '.wwwwwww.',
            'wwwWwwwwW',
            'wwWWwwwWW',
            'wwwWwwwwW',
            'wwwWwwwwW',
            'wwWwwwwWW',
            'wwwWwwwwW',
            'wwwWwwwwW']
MAGGIOLO_L = {'w': (RIVER, 8.2, 0.6), 'W': (RIVER, 5.8, 0.5)}

# Heads at the back right: a man in a top hat, a man in a dark hat.
TOPHAT = ['.kkk.',
          '.kkk.',
          '.kkk.',
          'kkkkk',
          '.sssh',
          '.ssSh',
          '.qSS.',
          '.SSS.',
          'ddddd',
          'ddddd',
          'ddddd',
          'ddddd']
HAT2 = ['.kkkk.',
        'kkkkkk',
        '.hsss.',
        '.hssS.',
        '..sqS.',
        '..SS..',
        'dddddd',
        'dddddd',
        'dddddd',
        'dddddd',
        'dddddd']
# A woman at the back right in a straw hat and a pale dress.
JEANNE = ['.yyyy.',
          'yyrRyy',
          '.hssh.',
          '.sscS.',
          '..qS..',
          '.llll.',
          'llllWl',
          'lWllWl',
          'llWllW',
          'lllWll']
BACK_L = {'k': (NAVY, 1.4, 0.3), 'd': (NAVY, 3.4, 0.7)}

# The young woman leaning on the table, her chin in her hand: a straw hat with red flowers.
ANGELE = ['....rRr....',
          '..yyrRryy..',
          '.yyyyyyyyyy',
          '...hsssh...',
          '...hcssSh..',
          '...hssSS...',
          '....qSaa...',
          '....SSaa...',
          '..ddlldad..',
          '.dddlldadd.',
          'ddddlladddd',
          'dddDlaaddd.',
          'ddDDaaDddd.',
          'ddDaadDdddd',
          'dddaaDddddd',
          'ddddDdddddd',
          'dddDDdddddd',
          'ddddDdddddd',
          'dddDDdddddd',
          'ddddDdddddd']
ANGELE_L = {'d': (WINE, 3.4, 0.8), 'D': (WINE, 2.2, 0.5)}

# The man astride the chair at the front right, facing left: boater, white vest, arms folded on
# the chair's back.
CAILLE = ['.....yyyyy...',
          '....yyYYyyy..',
          '....bbbbbbb..',
          '..YyyyyyyyyYY',
          '....csssshh..',
          '....ssssshh..',
          '....qsssShh..',
          '.....sSSS....',
          '......AAA....',
          '....aaWwwAa..',
          '...aawwwwwWAa',
          '..aAwwwwwwwWA',
          '..aAwwwwwwwWA',
          '..aawwwwwwwWA',
          '.aaaaaawwwwWA',
          '.AAAAAAAAwwWA',
          'KKKKKKKKKKKKK',
          'kkkkkkkkkkkkk',
          'BB.k.kWk.k.BB',
          'BBBk.kWk.kBBB',
          'BBBk.kWk.kBBB',
          'BBBkkkkkkkBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB',
          'BBBBk...kBBBB']
CAILLE_L = {'k': (BROWN, 3.0, 0.4), 'K': (BROWN, 4.6, 0.4), 'B': (NAVY, 3.4, 0.7)}

# The young woman at the front left, in profile to the right: a hat heaped with flowers, a dark
# blue dress with a white frill, her hand out to the dog.
ALINE = ['.......rRr.....',
         '....rrRrfrRr...',
         '...frRrrgrRrf..',
         '..yyyyyyyyyyyy.',
         'YYYYyyyyyyyyyyy',
         '...hhhhssss....',
         '...hhhsssssS...',
         '...hhhsscsss...',
         '....hhssssqS...',
         '.....HsSSS.....',
         '......SSS......',
         '....ddllldd....',
         '...dddllldddd..',
         '..ddddlllddddd.',
         '..dddddllddddaa',
         '.ddddDdddddddaa',
         '.dddDDdddddd...',
         '.ddddDddddddd..',
         'dddddDDdddddd..',
         'ddddDDDdddddd..']
ALINE_L = {'d': (NAVY, 3.6, 0.8), 'D': (NAVY, 2.2, 0.4)}

# The little dog on the table, its face to her; its front paw is drawn apart.
DOG = ['.ee....',
       'dddd...',
       'dKddddd',
       '.dddddd',
       '.dd..dd']
DOG_L = {'d': (BROWN, 2.0, 0.4), 'e': (BROWN, 3.0, 0.3), 'K': '#2C1C18'}


def aline_and_dog(pl, t):
    ax, ay = pl.at['aline']
    f = figure(ALINE, COMMON | ALINE_L, ax, ay)
    dx, dy = pl.at['dog']
    g = figure(DOG, DOG_L, dx, dy)
    up = paw(t)
    # the paw: on the cloth, then lifted in her fingers as if to wave
    if up < 0.25:
        g[(dx, dy + 5)] = tone(BROWN, 2.0, dx, dy + 5, 0.3)
    elif up < 0.75:
        g[(dx - 1, dy + 4)] = tone(BROWN, 2.4, dx - 1, dy + 4, 0.3)
    else:
        g[(dx - 1, dy + 3)] = tone(BROWN, 2.4, dx - 1, dy + 3, 0.3)
    f.update(g)
    return f


# ---- the balcony behind the people, and the table

def balcony(pl):
    """Below the rail: the balustrade's pale posts in blue shade, then the deck in warm light."""
    (xa, ya), (xb, yb) = pl.rail
    f = {}
    for x in range(N):
        y = ya + (yb - ya) * (min(x, xb) - xa) / (xb - xa)
        top = math.floor(y + 0.5)
        for row in range(top, N):
            j = row - top
            if x > xb and row < top + 2:
                continue
            if j == 0:
                c = tone(CLOTH, 8.4, x, row, 0.5)
            elif j == 1:
                c = tone(CLOTH, 6.0, x, row, 0.5)
            elif j < 9:
                post = (x + 1) % 5 == 0
                c = tone(CLOTH, 6.4 - 0.2 * j, x, row, 0.4) if post else mix(tone(RIVER, 3.6, x, row, 0.8), '#6C5C7C', 0.3)
            else:
                c = mix(tone(BROWN, 4.4 + 0.06 * (row - top), x, row, 0.9), '#C88C5C', 0.2)
            f[(x, row)] = c
    # the crowd at the back right, in shade behind the faces
    for x in range(46, N):
        for y in range(round(22 - 0.4 * (x - 46)) if pl.art else 30, N):
            if (x, y) not in f or y < 46:
                f[(x, y)] = mix(tone(NAVY, 3.6, x, y, 0.9), '#6C4C4C', 0.3)
    return f


def table(pl):
    """The white cloth in sunlight, warm where the light falls and blue-lilac in its folds and under
    each thing on it; bottles, glasses, plates and a bowl of fruit."""
    f = {}
    top = pl.table
    for y in range(top, N):
        right = 40 + 0.2 * (y - top)
        for x in range(N):
            edge = top - 0.06 * x
            if y < edge or x > right + 3:
                continue
            fold = math.sin((x * 0.55 - (y - top) * 0.9) / 1.3)
            light = 9.0 - 0.05 * (y - top) - 0.03 * x + (0.0 if fold > -0.6 else -1.0)
            if x > right:
                light = 6.6 - 0.8 * (x - right) + (0.8 if (y + x) % 5 == 0 else 0)     # the cloth hanging down
            c = tone(CLOTH, light, x, y, 0.7)
            sun = math.exp(-(((x - 14) / 13) ** 2 + ((y - top - 7) / 6) ** 2))
            f[(x, y)] = mix(c, '#FFF0C8', 0.35 * sun)
    shade = '#9CA0C8'

    def put(x, y, c):
        if 0 <= x < N and 0 <= y < N:
            f[(x, y)] = c
            CRISP.add((x, y))
    # bottles at the back of the table, each with a lit edge
    for bx, h, ramp in ((21, 9, LEAF), (24, 11, WINE), (29, 7, NAVY), (33, 9, LEAF)):
        for j in range(h):
            y = top + 2 - j
            w = 2 if j < h - 3 else 1
            for i in range(w):
                put(bx + i, y, tone(ramp, 1.8 + (3.4 if i == 0 and 1 < j < h - 3 else 0), bx + i, y, 0.2))
        put(bx + 2, top + 2, mix(f.get((bx + 2, top + 2), shade), shade, 0.6))
        put(bx + 2, top + 3, mix(f.get((bx + 2, top + 3), shade), shade, 0.4))
    # glasses: a bright rim, wine or gold in the bowl, a blue shadow beside
    for gx, gy, wine in ((18, top + 1, '#C8505C'), (27, top + 2, '#E8C070'), (37, top + 1, '#C8505C'),
                         (13, top + 7, '#E8C070'), (25, top + 8, '#C8505C'), (34, top + 6, '#E8C070'),
                         (19, top + 12, '#C8505C')):
        put(gx, gy, '#FFFFFF')
        put(gx + 1, gy, tone(CLOTH, 7.0, gx + 1, gy, 0.2))
        put(gx, gy + 1, wine)
        put(gx + 1, gy + 1, mix(wine, '#5C2C40', 0.4))
        put(gx, gy + 2, tone(CLOTH, 7.6, gx, gy + 2, 0.2))
        put(gx + 2, gy + 2, mix(f.get((gx + 2, gy + 2), shade), shade, 0.5))
    # plates
    for px_, py_ in ((29, top + 5), (8, top + 3), (30, top + 12)):
        for i in range(5):
            put(px_ + i, py_, tone(CLOTH, 9.6 if 0 < i < 4 else 7.4, px_ + i, py_, 0.2))
            put(px_ + i, py_ + 1, tone(CLOTH, 6.8, px_ + i, py_ + 1, 0.2))
    # the bowl of fruit: grapes, peaches and a pear, heaped
    bx, by = 3, min(top + 9, N - 6)
    fruit = ['...gg.....',
             '..pPpRr...',
             '.pPpPrRrY.',
             'pPpRrrYyYy',
             'bbbbbbbbbb',
             '.BBBBBBBB.']
    legend = {'p': (WINE, 4.6), 'P': (WINE, 3.0), 'R': (RED, 4.6), 'r': (RED, 6.4), 'Y': (STRAW, 7.2),
              'y': (STRAW, 8.4), 'g': (LEAF, 5.0), 'b': (CLOTH, 8.4), 'B': (CLOTH, 6.0)}
    for j, row in enumerate(fruit):
        for i, ch in enumerate(row):
            if ch in legend:
                put(bx + i, by + j, tone(*legend[ch], bx + i, by + j, 0.3))
    return f


def picture(k, art):
    pl = PLACES[art]
    t = beat(k)
    CRISP.clear()
    f = bank(pl, t, 24 + pose(k))
    pk.lay(f, balcony(pl))
    pk.lay(f, figure(TOPHAT, COMMON | BACK_L, *pl.at['back']), figure(HAT2, COMMON | BACK_L, *pl.at['back2']),
           figure(JEANNE, COMMON | BACK_L, *pl.at['jeanne']))
    pk.lay(f, figure(MAGGIOLO, COMMON | MAGGIOLO_L, *pl.at['maggiolo']))
    pk.lay(f, figure(LOUISE, COMMON | LOUISE_L, *pl.at['louise']))
    pk.lay(f, ellen(pl, t))
    pk.lay(f, figure(BARBIER, COMMON | BARBIER_L, *pl.at['barbier']))
    pk.lay(f, rail_man(pl, t))
    pk.lay(f, figure(ANGELE, COMMON | ANGELE_L, *pl.at['angele']))
    pk.lay(f, table(pl))
    pk.lay(f, aline_and_dog(pl, t))
    pk.lay(f, figure(CAILLE, COMMON | CAILLE_L, *pl.at['caille']))
    f = soften(f, set(CRISP))
    pk.lay(f, awning(pl, t))
    return f


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face what lies beside the clock keeps frame 0's light."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='light', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, MOMENTS)
    pk.finish(problems, code)
