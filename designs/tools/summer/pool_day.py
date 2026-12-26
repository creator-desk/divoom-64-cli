"""pool-day: Pool Day, the last of Summer Begins. A hot afternoon at a turquoise pool with pale coral tiles, a flowering
hedge and a round striped parasol. A big pink inflatable flamingo floats in it, a toy with a seam, a valve and a
sleepy, smug face, and a grandfather with a white beard sits in its ring and reads, his sunglasses pushed up. A girl
with her hair in two buns, in a yellow T-shirt and violet swimming shorts, stands on the diving board.

The story, once a loop: she bounces twice, leaps, tucks into a ball and drops. A huge crown of water rises, hangs
there and comes down on the reader. For a moment nothing moves but drips: his hair is flat and his book drips on
the float. Then she pops up, she waves and he laughs. She climbs the ladder back up to the board, and the two shake
themselves dry together, she her hair and he his book, so the picture is as it was when the loop joins.

The art version has the board high on a tower and the splash reaches the top of the panel. On the face the board is
low, the jump and the splash stay under the date, and she stands on the near tiles beside the short ladder before she
is back on the board. Everything but the splash and his laugh changes on even frames only, so that
each pose lasts two frames or more. The splash is one round shape with short crests that
fall outwards all round it: it grows, hangs still for four frames and sinks, and no pixel of it lights twice."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summer_kit as sk  # noqa: E402
from summer_kit import INK, N, mix, tone  # noqa: E402

SLUG = 'pool-day'
META = {"title": "Pool Day", "category": "everyday",
        "description": "Two bounces, one giant cannonball, and a flamingo float with a very wet reader in it. "
                       "#pool #summer #pixelart"}

# ---- when things happen (frames, all even)
DIP, UP1, LAND1, UP2, LAND2, LEAP, TUCK, DROP = 4, 6, 8, 10, 12, 14, 16, 18
RISE, CROWN, CRASH, HUSH, POP, WAVE, SWIM, CLIMB, HIGHER, SHAKE, DRY = 20, 22, 26, 28, 34, 36, 38, 40, 42, 44, 46

EYE = '#2A1022'
WHITE, FOAM, FOAM_D, SPRAY = '#FFFFFF', '#E2FAF8', '#B0ECEC', '#6CD4DC'
PINK_L, PINK, PINK_M, PINK_D = '#FFC4D4', '#FF86AE', '#F4609A', '#C83C80'
TILE, TILE_L, TILE_D = '#FFD8C4', '#FFF0E2', '#EDB0A0'


class Plan:
    """Where things stand in each version."""

    def __init__(self, art):
        self.art = art
        self.hedge, self.deck, self.water, self.near = (27, 33, 37, 60) if art else (34, 39, 42, 62)
        self.board = 30 if art else 57                             # the row of the board's top
        self.girl = 9
        self.rails, self.rungs = ((2, 10), (35, 39, 43, 47)) if art else ((1, 6), (56, 60))          # the ladder
        self.ring = (42, 50) if art else (42, 54)                  # the middle of the flamingo's ring
        self.neck = 28 if art else 21                              # how high its head stands over that
        self.splash = (18, 51) if art else (20, 57)                # where she goes in
        self.tuck = [(19, 17), (19, 44)] if art else [(18, 38), (18, 46)]
        # the crown: its dome, half as wide and as high as this, and the crests round its rim: where each springs from
        # (degrees, 0 at the left, 90 at the top), how long it is and how thick; its tip falls outwards
        self.dome = (14, 40) if art else (12, 22)
        self.crests = [(12, 5, 1.6), (30, 6, 1.9), (48, 8, 1.9), (65, 8, 2.0), (81, 7, 1.8), (97, 9, 2.0), (113, 8, 1.8),
                       (131, 11, 2.2), (150, 7, 1.9), (168, 5, 1.6)] if art else \
                      [(18, 5, 1.5), (40, 6, 1.7), (62, 5, 1.5), (82, 6, 1.7), (103, 5, 1.5), (123, 7, 1.7), (143, 6, 1.6),
                       (162, 5, 1.5)]
        self.drops = [(18, 1, 3), (5, 5, 3), (29, 3, 2), (1, 14, 2), (38, 9, 3), (41, 20, 2), (10, 3, 2)] if art else \
                     [(14, 31, 2), (6, 35, 3), (33, 32, 2), (37, 39, 2)]


RAIL = '#B8C4E4'

PLANS = {art: Plan(art) for art in (False, True)}


# ---- the place

def edge(plan, y):
    """The column where the pool's left side runs at row y."""
    return 9 - 7 * (y - plan.water) / (plan.near - plan.water)


def in_pool(plan, x, y):
    return plan.water <= y < plan.near and x >= edge(plan, y)


def cloud(x, y, w):
    d = {}
    for cx, cy, s in ((x, y, w * .45), (x + w * .34, y - w * .12, w * .6), (x + w * .72, y, w * .42)):
        for a in range(N):
            for b in range(N):
                if math.hypot(a - cx, b - cy) <= s / 2 and b <= y + w * .1:
                    d[(a, b)] = '#FFFFFA' if b < y else '#DFF4F8'
    return d


def parasol(plan):
    """A round parasol in yellow and white on a thin pale pole; its edge hangs in scallops."""
    cx, top = 26, plan.deck - (14 if plan.art else 11)
    h, r = (8, 11.5) if plan.art else (6, 8.5)
    d, n = {}, 7 if plan.art else 5
    for y in range(top, top + h + 1):
        v = min(1, (y - top + 1) / h)
        half = r * math.sqrt(1 - (1 - v) ** 2)
        for x in range(math.ceil(cx + .5 - half), math.floor(cx + .5 + half) + 1):
            s = (math.asin(max(-1, min(1, (x - cx - .5) / (half + .3)))) / math.pi + .5) * n
            if y == top + h and not .2 < s % 1 < .8:
                continue
            c, dark = (('#FFD43C', '#F0A030'), ('#FFFFFA', '#DCD0E4'))[math.floor(s) % 2]
            d[(x, y)] = dark if s > n * .68 or y >= top + h - 1 else c
    d = sk.outlined(d)
    d.update({(cx, top - 1): '#F0A030', (cx + 1, top - 1): '#F0A030'})
    return {**{(cx, y): tone('su_wood', 8) for y in range(top + h, plan.deck + 3)},
            **{(cx + 1, y): tone('su_wood', 4) for y in range(top + h, plan.deck + 3)}, **d}


def place(plan):
    """Everything that stands still, but for the water."""
    f = sk.ground(sk.SKIES['hot afternoon'])
    if plan.art:
        sk.lay(f, cloud(40, 11, 15))
    d = {}
    for x in range(N):                                             # the hedge, in round clumps
        top = plan.hedge + (1, 0, 0, 0, 1, 2, 1, 0, 0, 1, 2)[x % 11]
        for y in range(top, plan.deck + 1):
            v = y - top
            d[(x, y)] = tone('su_leaf', 7.2 if v < 1 else 6 if v < 3 else 4.8)
    for i, x in enumerate(range(2, N, 6)):                         # big blossoms, two by two
        y = plan.hedge + 2 + (i * 2) % 3
        c = ('#FF7088', '#FFFFFA', '#FFB04C')[i % 3]
        d.update({(x + a, y + b): c for a in (0, 1) for b in (0, 1)})
    for y in range(plan.deck, N):                                  # the tiles round the pool
        for x in range(N):
            if not in_pool(plan, x, y):
                d[(x, y)] = TILE
    for x in range(N):
        d[(x, plan.deck)] = TILE_L
        d[(x, plan.water - 1)] = TILE_D
        d[(x, plan.near)] = TILE_L
        if x % 8 == 5 and plan.art:
            for y in range(plan.near + 1, N):
                d[(x, y)] = TILE_D
    for y in range(plan.water, plan.near):
        d[(math.ceil(edge(plan, y)) - 1, y)] = TILE_L
    sk.lay(f, d, parasol(plan))
    x0, y0, w, h = (22, plan.near, 14, 4) if plan.art else (17, plan.deck + 1, 7, 2)      # the striped towel
    for x in range(x0, x0 + w):
        for y in range(y0, y0 + h):
            f[(x, y)] = ('#F0604C', '#FFFFFA', '#3C8CE0', '#FFFFFA')[(x - x0) // (2 if plan.art else 1) % 4]
    return f


def water(plan, k):
    """The pool: turquoise, paler far off, with broad soft lights that drift in close tones."""
    d, t = {}, 2 * math.pi * k / 48
    for y in range(plan.water, plan.near):
        u = (y - plan.water) / (plan.near - plan.water)
        for x in range(N):
            if in_pool(plan, x, y):
                s = 6.6 - 1.3 * u
                wave = math.sin(x * .30 + 1.6 * math.sin(y * .5 + t) + y * .25) + .6 * math.sin(x * .17 - y * .55 - t)
                s += .42 if wave > .85 else 0 if wave > -.7 else -.3
                if y == plan.water:
                    s = 4.4                                        # the shade under the far edge
                d[(x, y)] = tone('su_water', round(s * 5) / 5)
    return d


def tower(plan, bend):
    """The diving board; in the art version on a tower with steps. bend: how far its tip is down (or up, under 0)."""
    d, y0 = {}, plan.board
    if plan.art:
        for y in range(y0 + 2, 50):
            for x in range(0, 9):
                step = (y - y0) % 4 == 1
                d[(x, y)] = ('#3C8CE0' if x < 8 else '#2460B8') if x in (7, 8) else '#FFFFFA' if not step else '#A8B8DC'
    else:
        d.update(sk.rect(0, y0 + 2, 4, 62, lambda x, y: '#3C8CE0' if x < 3 else '#2460B8'))
    plank = {}
    for x in range(0, 18 if plan.art else 16):
        y = y0 + round(bend * (max(0, x - 4) / 13) ** 1.6)
        plank[(x, y)] = '#FFFFFA' if x < (14 if plan.art else 12) else '#FF7058'
        plank[(x, y + 1)] = '#B8C4E4' if x < (14 if plan.art else 12) else '#C8384C'
    return {**sk.outlined(d), **sk.outlined(plank)}


def ladder(plan):
    """The ladder before the tower, which she climbs: two rails that end in handles over the board, and its rungs."""
    left, right = plan.rails
    d = {(x, y): RAIL for x in plan.rails for y in range(*((25, 50) if plan.art else (51, 62)))}
    d.update({(x, y): RAIL for y in plan.rungs for x in range(left, right + 1)})
    return {q: c for q, c in sk.outlined(d).items() if q[1] < plan.near}


# ---- the girl

SKIN, SKIN_D = tone('su_skin_c', 7.2), tone('su_skin_c', 5.2)
SHIRT, SHIRT_L, SHIRT_D = tone('su_yellow', 6.2), tone('su_yellow', 8), tone('su_yellow', 4.8)
SHORTS, SHORTS_D = tone('su_violet', 5.4), tone('su_violet', 3.8)
HAIR = {'h': tone('su_hair_black', 4.4), 'H': tone('su_hair_black', 7), 'd': tone('su_hair_black', 3)}
HEADS = {                                                          # 10 wide, with two buns; and the same, wet
    'buns': ['.HHh..hHh.',
             'hhhh..hhhd',
             'hhhhhhhhhd',
             '.hHHhhhhh.',
             'hHhhhhhhhd',
             'hhhhffhhhd',
             'hhffffffhd',
             'hffffffffd',
             'hffffffffd',
             '.ffffffff.',
             '.ffffffff.',
             '..ffffff..'],
    'wet': ['..........',
            '.dd....dd.',
            'dHdd..dHdd',
            'dddd..dddd',
            '.dddddddd.',
            'dddddddddd',
            'ddddffdddd',
            'ddffffffdd',
            'dffffffffd',
            '.ffffffff.',
            '.ffffffff.',
            '..ffffff..'],
}


def face(mood, way):
    """{(column, row): e, c, m or t} on the girl's head: two eyes 2 high, cheeks and a mouth."""
    d = {}
    up = -1 if mood == 'up' else 0
    for x in (3 + way, 6 + way):
        d[(x, 7 + up)] = d[(x, 8 + up)] = 'e'
    for x in (1 + max(0, way), 8 + min(0, way)):
        d[(x, 9)] = 'c'
    a = 3 + way
    if mood in ('smile', 'up'):
        d.update({(a, 9): 'm', (a + 3, 9): 'm', (a + 1, 10): 'm', (a + 2, 10): 'm'})
    else:
        d.update({(a + i, 9): 'm' for i in range(4)})
        d.update({(a + 1, 10): 't', (a + 2, 10): 't'})
    return d


def head(style, mood, way, x0, y0):
    pal = dict(HAIR, f=SKIN, e=EYE, c=mix(SKIN, '#F0607C', .36), m=mix(tone('su_skin_c', 3), '#C02040', .5), t='#F0607C')
    px = sk.sprite(HEADS[style], pal, x0, y0)
    worth = {q: sk.HEAD for q in px}
    for (i, j), ch in face(mood, way).items():
        px[(x0 + i, y0 + j)] = pal[ch]
        worth[(x0 + i, y0 + j)] = sk.EYES if ch in 'em' else sk.HEAD
    return px, worth


def limb(points, c, w=2):
    return {(round(x), round(y)): v for (x, y), v in sk.thick(points, c, w).items()}


def girl(pose='stand', mood='smile', way=0, style='buns', hands=None, tilt=0):
    """The girl round (0, 0), the place between her soles, 22 high with her buns: (pixels, worth).
    pose: stand, dip (knees together and a little bent), air (knees together, legs straight down) or climb (one foot on a
    rung four rows up with the knee bent before her, the other leg straight on the rung below). hands: {side: (x, y)}."""
    low = {'dip': 1, 'climb': -2}.get(pose, 0)
    feet = {'stand': [((-2, -4), (-2, 0)), ((2, -4), (2, 0))],
            'dip': [((-1, -3), (0, -2), (-1, 0)), ((2, -3), (3, -2), (2, 0))],
            'air': [((-1, -4), (-1, 0)), ((1, -4), (1, 0))],
            'climb': [((-2, -7), (-5, -7), (-5, -4)), ((1, -6), (1, 0))]}[pose]
    fig = {}
    for n, pts in enumerate(feet):
        fig.update(limb(pts, SKIN if n == 0 else SKIN_D))
        x, y = pts[-1]
        fig.update({(x + i - (n == 0), y): (SKIN, SKIN_D)[n] for i in (0, 1)})
    for y in range(-11, -3):
        half = (3, 3, 3, 3, 3, 3, 3, 4)[y + 11]
        for x in range(-half, half + 1):
            c = SHIRT_L if x < -1 else SHIRT_D if x > half - 2 else SHIRT
            if y >= -6:
                c = SHORTS if x < 1 else SHORTS_D
            fig[(x, y + low)] = c
    limbs = {}
    for side in (-1, 1):
        hx, hy = (hands or {}).get(side, (side * 5, -5))
        sx, sy = side * 3, -10 + low
        limbs.update(limb([(sx, sy), (hx, hy)], SKIN if side < 0 else SKIN_D))
        limbs.update(limb([(sx, sy), (sx + (hx - sx) * .35, sy + (hy - sy) * .35)], SHIRT_L if side < 0 else SHIRT_D, 2.2))
    hd, worth = head(style, mood, way, -5 + tilt, -23 + low)
    body = sk.outlined(fig)
    body.update({q: c for q, c in sk.outlined(limbs).items() if q in limbs or q not in fig})
    body.update(sk.outlined(hd))
    return body, {q: worth.get(q, sk.BODY) for q in body}


def ball():
    """The girl tucked into a small ball round (0, 0), from the side: her back on the left, her knees under her chin, her
    sleeves round both shins with the hands clasped before them, and her feet with the toes down and forward."""
    d = sk.sprite(['.yyyyyy.ssSS.',
                   'yyyyyyo.ssSS.',
                   'yyyyyyyyyyyhh',
                   'yyooyyyyyyyhh',
                   'yyyyooIssISS.',
                   'yyyooIIssISS.',
                   'vvvvw..ssISS.',
                   '.vvww..sssISS',
                   '........ss.SS'],
                  {'y': SHIRT_L, 'o': SHIRT_D, 's': SKIN, 'S': SKIN_D, 'h': SKIN, 'I': INK, 'v': SHORTS, 'w': SHORTS_D}, -6, 2)
    hd, worth = head('buns', 'beam', 1, -6, -9)
    body = {**sk.outlined(d), **sk.outlined(hd)}
    return body, {q: worth.get(q, sk.BODY) for q in body}


def swimmer(mood, way, hand=None):
    """Her head and shoulders over the water, (0, 0) on the water line; hand: where the waving one is."""
    d = {}
    for y in range(-2, 1):
        for x in range(-4, 5):
            d[(x, y)] = SHIRT_L if x < -1 else SHIRT_D if x > 2 else SHIRT
    body = sk.outlined(d)
    if hand:
        arm = limb([(-4, -1), (-7, -4), hand], SKIN_D)
        arm.update({(hand[0] + a, hand[1] + b): SKIN for a in (0, 1) for b in (-1, 0)})
        body.update(sk.outlined(arm))
    hd, worth = head('wet', mood, way, -5, -14)
    body.update(sk.outlined(hd))
    body = {q: c for q, c in body.items() if q[1] <= 0}
    for x in range(-8, 9):                                         # the water round her, pale
        body[(x, 1)] = FOAM
        if abs(x) < 6:
            body[(x, 2)] = FOAM_D
        elif abs(x) == 8 or abs(x) == 7:
            body[(x, 0)] = FOAM
    return body, {q: worth.get(q, sk.BODY) for q in body}


# ---- the flamingo

def turned(p, deg):
    a = math.radians(deg)
    return p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)


RX, RY, HX, HY = 18.4, 7.4, 10.0, 2.6                              # the ring outside, and its hole


def ring(lean):
    """The ring round (0, 0), as (back, front): what is behind the reader and what is before him."""
    back, front = {}, {}
    for y in range(-14, 15):
        for x in range(-22, 23):
            a, b = turned((x, y), -lean)
            if math.hypot(a / RX, b / RY) > 1:
                continue
            if math.hypot(a / HX, (b + 2) / HY) <= 1:
                back[(x, y)] = PINK_D if b < -2.6 else mix(PINK_D, '#701C58', .5)
                continue
            v = b / (RY * math.sqrt(max(.01, 1 - (a / RX) ** 2)))  # -1 at the far edge, 1 at the near one
            c = PINK if v < .35 else PINK_M if v < .72 else PINK_D
            if b > 0 and abs(v - .16) < .12 and abs(a) < 16:
                c = PINK_L                                         # the light along its top
            if a > 13 and v > -.2:
                c = PINK_M if v < .5 else PINK_D
            (front if b > -1.2 else back)[(x, y)] = c
    for a in range(-16, 17, 1):                                    # the seam
        b = .56 * RY * math.sqrt(1 - (a / RX) ** 2)
        x, y = turned((a, b), lean)
        q = (round(x), round(y))
        if q in front and a % 4 != 0:
            front[q] = PINK_D
    for a, b in ((-13, .2), (-12, .2), (-14, 1.2)):                # a shine
        x, y = turned((a, b), lean)
        front[(round(x), round(y))] = '#FFFFFA'
    x, y = turned((10, 2.6), lean)                                 # the valve
    front.update({(round(x) + i, round(y) + j): '#FFFFFA' if j == 0 else '#D8B8D0' for i in (0, 1) for j in (0, 1)})
    tail = {}                                                      # a soft plume, turned up to a point
    for i in range(25):
        u = i / 24
        x, y = turned((-14.5 - 6.5 * u + 2.5 * u * u, -.5 - 3 * u - 4.5 * u * u), lean)
        tail.update({q: PINK_M if q[0] - x + q[1] - y > .3 * (2.8 - 2.2 * u) else PINK
                     for q in limb([(x, y), (x, y)], PINK, 5.6 - 4.2 * u)})
    whole = sk.outlined({**tail, **back, **front})
    back = {q: c for q, c in whole.items() if q not in front}
    inner = {(x, y + 1) for x, y in back if (x, y + 1) in front}
    return back, {q: mix(c, WHITE, .35) if q in inner and abs(q[0]) < 12 else c for q, c in front.items()}


FLAMINGO = ['.....lpppp..',
            '...lppppppp.',
            '..lppppppppm',
            '..pLLLLppppm',
            '..pKKKKppppm',
            '.cppKKpppppm',
            'cccppppppmm.',
            'cccccDppmm..',
            'kkccDDpmm...',
            'kkkc........',
            '.kkk........',
            '..kk........']


def neck(high, lean):
    """The flamingo's neck and head, round the ring's middle."""
    pts = [turned(p, lean) for p in ((14.5, 0), (17, -high * .30), (15.5, -high * .58), (12.5, -high * .80), (10, -high + 1))]
    line = sk.curve(pts)
    d = {}
    for off, c, w in ((0, PINK_M, 6.4), (-.9, PINK, 4.4), (-1.9, PINK_L, 1.5)):
        d.update(limb([(x + off, y) for x, y in line], c, w))
    hx, hy = round(pts[-1][0]) - 7, round(pts[-1][1]) - 5
    hd = sk.sprite(FLAMINGO, {'l': PINK_L, 'p': PINK, 'm': PINK_M, 'L': PINK_L, 'D': '#A82C68', 'K': EYE,
                              'c': '#FFF0DC', 'k': '#4A2A50'}, hx, hy)
    out = sk.outlined(d)
    out.update(sk.outlined(hd))
    for q in d:                                                    # no line where the head joins the neck
        if q not in hd and out[q] == INK and q[0] > hx + 7 and q[1] > hy + 6:
            out[q] = d[q]
    worth = {q: sk.EYES if c == EYE else sk.HEAD for q, c in hd.items()}
    return out, worth


# ---- the reader

OLD, OLD_D = tone('su_skin_e', 7.8), tone('su_skin_e', 5.6)
OLD_L = tone('su_skin_e', 8.8)
MAN = {'dry': ['..LLffff..',
               '.LLfffffF.',
               '.kKkkkKkk.',
               'wkkkffkkkv',
               'wffffffffv',
               'wffffffffv',
               'wffffffffv',
               '.ffffffff.',
               '.WffffffW.',
               '.WwwwwwwW.',
               '..Wwwwwv..'],
       'wet': ['..LLffff..',
               '.LLfffffF.',
               '.LfffkKkk.',
               'wkKkkkkkkv',
               'wkkkfffffv',
               'Wffffffffv',
               'wffffffffv',
               'wffffffffv',
               'wWffffffWv',
               '.WwwwwwwW.',
               '.Wwvwwvwv.',
               '..w.wv.v..']}
SHADES, SHADES_L = '#2C2450', '#7468B4'
COVER, COVER_D, PAGE, SUN = '#7C4CC8', '#54309C', '#FFFAEC', '#FFD43C'
OPEN = ['ppppp.ppppp', 'cccccdcccoc', 'cccccdcyycc', 'cccccdcyycc', 'cccccdccccc']
SOAKED = ['ppppppppppp', 'cccccdccccc', 'cccccdcyycc', 'cccccdcyycc', 'cccccdccccc', 'c..........']      # one corner is bent down
# shaken out between both hands: the open book, tipped
SHAKEN = {(i, j + round((5 - i) * .45)): ch for j, row in enumerate(OPEN) for i, ch in enumerate(row)}


def reader(k, back=0):
    """The grandfather from the waist up, (0, 0) the middle of the ring: (pixels, worth). back: how far his
    head is tipped back as he laughs."""
    mood = sk.at_frame([(0, 'read'), (RISE, 'gasp'), (HUSH, 'blank'), (POP, 'laugh'), (DRY, 'read')], k)
    wet = CRASH <= k < DRY
    d = {}
    for y in range(-9, 3):
        half = 4 if y == -9 else 5
        for x in range(-half, half + 1):
            d[(x, y)] = tone('su_mint', 7.4 if x < -1 else 6.2 if x < 3 else 4.8)
    for x, y in ((-4, -7), (2, -8), (-2, -3), (3, -4), (-4, 0), (1, 0)):              # white blossoms on his shirt
        if y == 0 and HUSH <= k < SHAKE:                           # none under the soaked book
            continue
        d.update({(x + a, y + b): '#FFFFFA' for a in (0, 1) for b in (0, 1)})
    body = sk.outlined(d)
    legend = {'p': PAGE, 'c': COVER, 'd': COVER_D, 'y': SUN, 'o': COVER}
    sleeve, sleeve_d = tone('su_mint', 7.4), tone('su_mint', 4.8)

    def arm(side, *pts):
        a = limb([(side * 5, -7), *pts], OLD if side < 0 else OLD_D)
        x, y = pts[0]
        a.update(limb([(side * 5, -7), (side * 5 + (x - side * 5) * .6, -7 + (y + 7) * .6)], sleeve if side < 0 else sleeve_d, 2.8))
        return a
    if mood == 'read':
        book = sk.sprite(OPEN, legend, -5, -5)
        arms = {**arm(-1, (-7, -3), (-6, -1)), **arm(1, (7, -3), (6, -1))}
    elif mood == 'gasp':                                           # he looks up, and the book sinks
        book = sk.sprite(OPEN, legend, -5, -3)
        arms = {**arm(-1, (-8, -4), (-6, 0)), **arm(1, (8, -4), (6, 0))}
    elif k < SHAKE:                                                # soaked, but still held up where he read it
        book = sk.sprite(SOAKED, legend, -5, -5)
        arms = {**arm(1, (7, -4), (6, -2)), **arm(-1, (-7, -4), (-6, -2))}
    else:                                                          # he shakes it out between both hands
        book = {(x - 5, y - 7): legend[ch] for (x, y), ch in SHAKEN.items() if ch in legend}
        arms = {**arm(-1, (-8, -5), (-6, -2)), **arm(1, (8, -8), (6, -6))}
    body.update(sk.outlined(arms))
    body.update(sk.outlined(book))
    if mood in ('read', 'gasp'):                                   # thumbs on the covers
        at = -2 if mood == 'read' else 0
        body.update({(side * 5, y): c for side, c in ((-1, OLD), (1, OLD_D)) for y in (at, at + 1)})
    elif k < SHAKE:                                                # a hand at each side
        for side in (-1, 1):
            hand = sk.outlined({(side * a, b): OLD if side < 0 else OLD_D for a in (5, 6) for b in (-3, -2)})
            body.update({q: c for q, c in hand.items() if c != INK or q in book})
    else:
        body.update({(-5, -3): OLD, (-5, -2): OLD, (5, -7): OLD_D, (5, -6): OLD_D})
    pal = {'w': tone('su_white', 7.6), 'W': '#FFFFFA', 'v': tone('su_white', 5), 'k': SHADES, 'K': SHADES_L,
           'f': OLD, 'L': OLD_L, 'F': OLD_D}
    y0 = -20 - back
    hd = sk.sprite(MAN['wet' if wet else 'dry'], pal, -5, y0)
    worth = {q: sk.HEAD for q in hd}
    mouth = '#7C1C34'
    eyes = [(x, y) for x in (2, 6) for y in (4, 5, 6)] if mood == 'gasp' else [(3, 5), (6, 5), (3, 6), (6, 6)]
    marks = {q: EYE for q in eyes}
    if mood == 'gasp':
        marks.update({(x + 1, y): EYE for x, y in eyes})
        marks.update({(2, 4): '#FFFFFF', (6, 4): '#FFFFFF'})
        marks.update({(x, y): mouth for x in (4, 5) for y in (8, 9)})
    elif mood == 'read':
        marks.update({(4, 9): mouth, (5, 9): mouth, (3, 8): mouth, (6, 8): mouth})
    elif mood == 'blank':
        marks.update({(4, 8): mouth, (5, 8): mouth})
    else:
        marks.update({(x, 8): mouth for x in (3, 4, 5, 6)})
        marks.update({(4, 9): '#F0607C', (5, 9): '#F0607C'})
    for x in (1, 8):
        marks[(x, 7)] = mix(OLD, '#F0607C', .4)
    for (x, y), c in marks.items():
        hd[(x - 5, y0 + y)] = c
        worth[(x - 5, y0 + y)] = sk.EYES if c in (EYE, mouth) else sk.HEAD
    body.update(sk.outlined(hd))
    return body, {q: worth.get(q, sk.BODY) for q in body}


# ---- the splash

# (how tall, how wide, how many tones paler): it grows over three frames, hangs for four and sinks over five
STAGES = {DROP + 1: (.1, .5, 1), RISE: (.24, .62, 0), RISE + 1: (.7, .92, 0), **{k: (1, 1, 0) for k in range(CROWN, CRASH)},
          CRASH: (.76, 1.03, 0), CRASH + 1: (.54, 1.03, 0), HUSH: (.41, 1, 0), HUSH + 1: (.22, .92, 1), HUSH + 2: (.08, .8, 2)}


def crown(plan, stage):
    """The splash in one stage, (how tall, how wide, how many tones paler). One shape: a round dome with
    short crests all round its rim that fall outwards, and drops round it; white inside, turning to the pool's own colour at
    its edge."""
    x0, y0 = plan.splash
    tall, wide, pale = stage
    half, high = plan.dome
    deep = {}

    def dab(x, y, r):
        for b in range(math.floor(y - r), math.ceil(y + r) + 1):
            for a in range(math.floor(x - r), math.ceil(x + r) + 1):
                v = r - math.hypot(a - x, b - y)
                if v >= 0 and b <= y0 + 3:
                    deep[(a, b)] = max(deep.get((a, b), -9), v + .3 * ((x - a) + (y - b)) / r)      # lit from the left
    for b in range(round(high * tall) + 1):                        # the dome, broad at its foot
        far = half * wide * 1.16 * max(0, 1 - (b / (high * tall + .01)) ** 1.8) ** .75
        for a in range(-round(far), round(far) + 1):
            deep[(x0 + a, y0 - b)] = min(far - abs(a), (high * tall - b) * .8) * .6
    for turn, long, r in plan.crests:                              # short, bending outwards and down, a bead at the tip
        ux, uy = -math.cos(math.radians(turn)), math.sin(math.radians(turn))
        ax, ay = x0 + half * wide * .9 * ux, y0 - high * tall * .9 * uy
        for i in range(21):
            u = i / 20
            dab(ax + ux * long * (1.1 * u + .5 * u * u) * wide, ay - tall * long * (1.35 * uy * u - .95 * u * u),
                r * (1.5 - 1.05 * u + .3 * (u > .92)))
    tops = {}
    for a, b in deep:
        tops[a] = min(b, tops.get(a, b))
    for a, top in tops.items():                                    # under a crest the water falls: paler foam, no gap
        for b in range(top, y0 + 1):
            deep.setdefault((a, b), .3)
    d = {q: (WHITE, FOAM, FOAM_D, SPRAY, SPRAY)[(0 if v > 1.2 else 1 if v > .5 else 2) + pale] for q, v in deep.items()}
    d = sk.outlined(d, '#38B4C8' if tall == 1 else SPRAY)                # a dark edge only while it hangs still
    if not plan.art:                                               # no dark edge on the pale tiles, and the low ones stay dry
        d = {q: SPRAY if c == '#38B4C8' and q[0] < 9 else c for q, c in d.items() if q[0] > 5 or q[1] < 48}
    if tall == 1:                                                  # streaks that fan out from its foot and bend over
        for turn, _, _ in plan.crests:
            if 75 < turn < 105:
                continue
            ux, uy = -math.cos(math.radians(turn)), math.sin(math.radians(turn))
            for i in range(18, 29):
                u = i / 32
                q = (round(x0 + half * 1.25 * ux * u ** 2), round(y0 - high * (uy * u + .12 * math.sin(math.pi * u))))
                if d.get(q) == WHITE:
                    d[q] = FOAM_D
    if tall == 1:
        for x, y, r in plan.drops:
            px = {q: WHITE for q in sk.disc(x, y, r)}
            d.update({(a, b): FOAM_D if (a, b + 1) not in px else c for (a, b), c in px.items()})
            d.update({(a, b + 1): '#38B4C8' for a, b in px if (a, b + 1) not in px})
    far = round(16.4 * min(1, wide))
    for a in range(-far, far + 1):                                 # foam where it leaves the water
        h = (4.2 if tall > .3 else 2.8) * math.sqrt(1 - (a / (far + .5)) ** 2) + .6 * math.sin(a * 1.1)
        for b in range(round(-h), round(h) + 1):
            d[(x0 + a, y0 + 1 + b)] = (WHITE, FOAM, FOAM_D, SPRAY)[(0 if b < h - 2 else 1 if b < h - 1 else 2) + (pale > 1)]
    return d


def douse(k):
    """The water that lands on the reader, round his own (0, 0): a cap on his head that runs down both sides."""
    if k != CRASH:
        return {}
    rows = ['...w...w......', '.w.ww.www..w..', '..wwwwwwwww.ww', '.wwwwwwwwwwww.', 'wwwffwwffwwww.', 'wwf.f.ff..ffww',
            'wf.........fw.', 'wf.........ffw', 'f...........fw', 'wf..........f.', 'w...........fw', '............f.']
    return sk.outlined(sk.sprite(rows, {'w': WHITE, 'f': FOAM_D}, -7, -24), SPRAY)


def ripples(plan, k):
    """After the splash: a flat ring of foam that widens and fades."""
    x0, y0 = plan.splash
    got = {HUSH + 2: (13, .65), HUSH + 4: (17, .4), POP: (12, .35), WAVE: (16, .25)}.get(k)
    if not got:
        return {}
    r, a = got
    return {(x, y): a for y in range(N) for x in range(N)
            if in_pool(plan, x, y) and abs(math.hypot(x - x0, (y - y0 - 1) * 2.6) - r) < 1.5}


# ---- a frame

BACK = {}
# how the flamingo rides: (from this frame on, (rows down, degrees of lean))
RIDE = [(0, (0, 0)), (4, (0, 0)), (12, (1, 0)), (CROWN, (0, 4)), (CRASH, (1, 1)), (HUSH, (1, -4)),
        (HUSH + 2, (0, -1)), (HUSH + 4, (1, 1)), (POP, (0, 0)), (WAVE + 2, (1, 0)), (SHAKE, (0, 0))]


def act(plan, k):
    """The girl: (x, y, pixels, worth, is she in front of the flamingo), or None under the water."""
    x, y = plan.girl, plan.board - 1
    wide = {-1: (-8, -7), 1: (8, -7)}
    out = {-1: (-7, -5), 1: (7, -5)}
    back = {-1: (-7, -4), 1: (7, -4)}
    high = {-1: (-8, -15), 1: (8, -15)}
    if k < DIP or k >= DRY:
        return x, y, *girl('stand', 'smile', 1)
    if k < RISE:
        if k in (DIP, LAND1, LAND2):
            down = {DIP: 0, LAND1: 1, LAND2: 1}[k]
            return x, y + down, *girl('dip', 'smile' if k == DIP else 'beam', 1, hands=out if k == DIP else wide)
        if k in (UP1, UP2, LEAP):
            up = {UP1: 3, UP2: 5, LEAP: 5}[k] if plan.art else {UP1: 2, UP2: 3, LEAP: 3}[k]
            return x + (3 if k == LEAP else 0), y - up, *girl('air', 'beam', 1, hands=high)
        return *plan.tuck[0 if k == TUCK else 1], *ball()
    if k < POP:
        return None
    sx, sy = plan.splash[0] - (not plan.art), plan.splash[1]
    if k < SWIM:
        return sx, sy + 1, *swimmer('beam', 1 if k < WAVE else 0, (-8, -10) if k >= WAVE else None)
    if k < CLIMB:
        return sx - 6, sy + 1, *swimmer('smile', -1)
    if k < SHAKE:
        if plan.art:                                               # up the ladder from the side, both hands on its rail
            return 8, 38 if k >= HIGHER else 46, *girl('climb', 'smile', -1, 'wet', {-1: (-6, -13), 1: (-6, -10)})
        if k >= HIGHER:
            return x, y, *girl('stand', 'smile', -1, 'wet', out)
        return 11, 62, *girl('stand', 'smile', -1, 'wet', {-1: (-5, -8), 1: (5, -5)})      # out, on the near tiles
    return x, y, *girl('stand', 'beam', -1, 'wet', back, -1)


def drips(plan, k, cx, cy, she):
    """Drops, two px high, that fall from the wet pair, and those they shake off."""
    spots = {HUSH: [(-9, -3), (8, -9)], HUSH + 2: [(-7, 1), (9, -3)], HUSH + 4: [(-9, -2), (7, -8)],
             SHAKE: [(-12, -9), (-10, 0), (11, -14), (9, -2)]}.get(k, [])
    out = [(cx + a, cy + b) for a, b in spots]
    book = {HUSH + 2: [(-3, 1), (2, 2)], POP: [(0, 2), (4, 1)], SWIM: [(-2, 2), (3, 1)], HIGHER: [(1, 2), (4, 1)]}.get(k, [])
    if k == SHAKE:
        y = plan.board - 1
        out += [(1, y - 21), (17, y - 18), (18, y - 11), (1, y - 10)]
    if she and POP <= k < SHAKE:                                   # and one that falls from her wet hair, again and again
        out.append((she[0] + 7, she[1] + {POP: 0, WAVE: 4, SWIM: 0, CLIMB: 4, HIGHER: 0}[k] - (12 if k < CLIMB else 22)))
    d = {(cx + a, cy + b + i): ('#D0F4F8', '#58C0E0')[i] for a, b in book for i in (0, 1)}     # from the book's lower edge
    for x, y in out:
        d.update({(x, y): WHITE, (x, y + 1): '#58C0E0', (x + 1, y): '#D0F4F8', (x + 1, y + 1): '#58C0E0'})
    return d


def frame(k, art):
    t, k = k, k // 2 * 2                                           # only the splash and his laugh know the odd frames
    plan = PLANS[art]
    if art not in BACK:
        BACK[art] = place(plan)
    f, worth = dict(BACK[art]), {}

    def put(got, x, y):
        px, dear = got
        sk.lay(f, sk.moved(px, x, y))
        worth.update({(x + a, y + b): w for (a, b), w in dear.items()})
    sk.lay(f, water(plan, k))
    cx, cy = plan.ring
    down, lean = sk.at_frame(RIDE, k)
    for y in range(plan.water, plan.near):                         # its shade and its pink image on the water
        for x in range(N):
            q = math.hypot((x - cx - 1) / 19, (y - cy - 5) / 5)
            if in_pool(plan, x, y) and q <= 1:
                f[(x, y)] = mix(mix(f[(x, y)], '#1C6CA8', .5), PINK_M, .22)
    for q, a in ripples(plan, k).items():
        f[q] = mix(f[q], FOAM, a)
    cy += down
    bend = {DIP: 1, LAND1: 3, LAND2: 4, LEAP: -2, UP1: -1, UP2: -1, TUCK: 1}.get(k, 0)
    sk.lay(f, tower(plan, bend))
    stage = STAGES.get(t)
    if stage:                                                      # behind the flamingo, so that no tongue hides a face
        sk.lay(f, crown(plan, stage))
    sk.lay(f, ladder(plan))                                        # nearer than the splash
    back, front = ring(lean)
    sk.lay(f, sk.moved(back, cx, cy))
    put(neck(plan.neck, lean), cx, cy)
    put(reader(k, SWIM <= t < SWIM + 3), cx - 3, cy - 1)       # he throws his head back for three frames
    sk.lay(f, sk.moved(front, cx, cy))
    she = act(plan, k)
    if she:
        put(she[2:], *she[:2])
    sk.lay(f, sk.moved(douse(k), cx - 3, cy - 1))
    sk.lay(f, drips(plan, k, cx - 3, cy - 1, she))
    if not art:                                                    # nothing stirs beside the clock
        f.update({q: BACK[art][q] for q in f if sk.near_calm(*q)})
    return f, worth


KEEP = {INK, EYE, PINK, PINK_L, PINK_M, PINK_D, WHITE, FOAM, FOAM_D, SPRAY}
KEYS = (0, 10, 16, 22, 26, 32, 36, 44)

if __name__ == '__main__':
    problems, code = sk.build(SLUG, frame, META, text='dark', keep=KEEP)
    sk.review(SLUG, KEYS)
    sk.finish(problems, code)
