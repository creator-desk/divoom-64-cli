"""Open-Air Cinema: neighbours in deckchairs on a city roof watch a film of a little boat and a whale, thrown on the brick wall of the next house. Film IV: Summer Matinee.

The picture: a warm night over the city. The next house is taller, and its blank brick side wall holds a large soft-edged picture in silver blue, with the wall's courses showing through it. Eight people watch from our roof: a woman with a silver bun and a bowl of popcorn,
two on cushions with his arm round her, a father with his child on his lap, two in deckchairs in the row behind, and one just back from the popcorn cart. The projector stands on a covered table at the right and its light widens to the wall.
Strings of bulbs hang over the roof and along the parapet. Behind are dark towers, a water tank and a slim moon; none of them is a real building.

The film is our own, in three shots: a boat under the moon; a whale that comes up beside it; the whale's tail waving goodbye. It has no cut: each shot melts into the next over nine frames, all in one blue ramp. The moon of the last shot is the moon of the first.

Scale: the near row has 13 px to the metre (1.7 m standing would be 22 px, seated about 17), the row behind 10 to 11 (the one at the cart is 19 px), the wall about 6, so the film is some 5 m wide. A true brick there is half a pixel high: only soft courses are shown, every third row, each level for the whole width.

The story, one a loop: she eats a piece of popcorn; the whale comes up, the couple lean together and the child points at the wall; she eats another; the tail sinks, the arm goes down, the two sit up again, and the boat sails on. The film's light on hair and shoulders follows its brightness; the bulbs swell by turns, each once a loop.

The face: the same people under a calm blue sky for the clock and date; the wall and the film lie below row 28 and nothing above that changes beside the digits.

Helpers to reuse: film and shot (a picture within the picture, as ramp steps), GRAN, DAD, PAIR, BRAID, BLOND and GUEST, CART, PROJECTOR, TANK, strings, beam.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rooftop-cinema'
FRAMES, SPEED = 48, 200
META = {"title": "Open-Air Cinema", "category": "creative",
        "description": "Neighbours in striped deckchairs on a city roof watch a film on the brick wall next door: a little boat, a moonlit sea and a whale that comes up to say hello. "
                       "#cinema #summernight #pixelart"}
# a clock in warm cream and a date in apricot, for a deep blue night
TEXT = ('#FFF4DC', '#FFC27A')

pk.register_ramps({
    # the night: deep blue (0-3), violet (4-6), plum and rose over the streets (7-10)
    'fm_cinema_sky': pk.make_ramp(['#0E1648', '#1A2362', '#2C3080', '#4A3C92', '#774A98', '#A85C90']),
    # brick: aubergine (0-2), plum red (3-5), brick (6-8), lit (9-10)
    'fm_cinema_brick': pk.make_ramp(['#26163C', '#42204A', '#6A2E50', '#96444E', '#C06A58', '#E8A078']),
    # the film's own light: deep blue (0-2), steel (3-5), silver blue (6-8), white (9-10)
    'fm_cinema_film': pk.make_ramp(['#12245C', '#26509A', '#4C86CC', '#86B8EA', '#C6E2FA', '#FBFEFF']),
    # the roof's boards: violet shade (0-2), brown (3-5), lamplit (6-10)
    'fm_cinema_deck': pk.make_ramp(['#1E1638', '#38244A', '#5C3650', '#8A5454', '#BE805E', '#EEC08A']),
    'fm_cinema_town': pk.make_ramp(['#14163E', '#20205A', '#322C72', '#4C3C86', '#6C5098', '#9670A8']),
    'fm_cinema_bulb': pk.make_ramp(['#5A2C50', '#A4504C', '#E88C40', '#FFC054', '#FFE28E', '#FFFADC']),
    'fm_cinema_wood': pk.make_ramp(['#2A1830', '#5A3038', '#925440', '#C88850', '#F2C67C', '#FFEBB8']),
    'fm_cinema_coral': pk.make_ramp(['#3A1236', '#7A2240', '#C23A48', '#EE6A58', '#FFA484', '#FFDCC4']),
    'fm_cinema_teal': pk.make_ramp(['#0C2444', '#0E4A66', '#16807E', '#3CB49C', '#8EDCBC', '#DCF8E4']),
    'fm_cinema_gold': pk.make_ramp(['#4A2438', '#94502E', '#D88E30', '#F8C44C', '#FFE48C', '#FFF8D4']),
    'fm_cinema_cream': pk.make_ramp(['#3A3060', '#6E6088', '#AA96A4', '#DCC8B8', '#F6E8CE', '#FFFCF0']),
    'fm_cinema_lilac': pk.make_ramp(['#241848', '#48307A', '#7650A8', '#A47ACC', '#D0B0EA', '#F2E4FC']),
    'fm_cinema_leaf': pk.make_ramp(['#0C2038', '#12423E', '#24703E', '#5AA048', '#A6CC60', '#ECF2A8']),
    'fm_cinema_skin': pk.make_ramp(['#281024', '#54262E', '#864436', '#B66A48', '#DC9468', '#FFD0AE']),
    'fm_cinema_hair': pk.make_ramp(['#140C24', '#30192C', '#64302C', '#AC5A34', '#DE9C54', '#F8E2B2']),
})
SKY, BRICK, FILM, DECK, TOWN, BULB = ('fm_cinema_' + w for w in ('sky', 'brick', 'film', 'deck', 'town', 'bulb'))
WOOD, CORAL, TEAL, GOLD, CREAM, LILAC, LEAF, SKIN, HAIR = ('fm_cinema_' + w for w in ('wood', 'coral', 'teal', 'gold', 'cream', 'lilac', 'leaf', 'skin', 'hair'))
FINE = (SKY, FILM)                     # ramps laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(np.asarray(step) * per) / per


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, x, y, by):
        if 0 <= x < N and 0 <= y < N and self.step[y, x] >= 0:
            self.step[y, x] = min(10, max(0, self.step[y, x] + by))

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its first row on row `y0`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version; rows count from the top

PLAN = {
    True: dict(sky=[(0, 0.6), (8, 2.0), (18, 4.2), (28, 6.2), (36, 8.0)], wall=(6, 10, 51), film=(14, 13, 45, 35), rail=38, mid=0, near=0, lens=(54, 38)),
    False: dict(sky=[(0, 0.4), (14, 1.6), (24, 3.0), (30, 5.4), (38, 8.0)], wall=(6, 29, 51), film=(14, 31, 45, 44), rail=45, mid=6, near=4, lens=(54, 44)),
}


# ---- the film: three shots in one blue ramp, painted as steps; letters j .. t are steps 0 .. 10

TONE = {c: i for i, c in enumerate('jklmnopqrst')}
BOAT = {True: [
    '......m......',
    '.....sm......',
    '.....sm.r....',
    '....ssm.rr...',
    '....ssm.rr...',
    '...sssm.rrr..',
    '...sssm.rrr..',
    '..ssssm.rrrr.',
    '..ssssm.rrrr.',
    '.sssssm......',
    '......m......',
    'qqqqqqqqqqqqq',
    '.kkkkkkkkkkk.',
    '..kkkkkkkkk..'], False: [
    '....m....',
    '...sm.r..',
    '...sm.r..',
    '..ssm.rr.',
    '..ssm.rr.',
    '.sssm.rrr',
    '....m....',
    'qqqqqqqqq',
    '.kkkkkkk.']}
FAR_BOAT = ['..s..', '.ss.r', '.ss.r', 'sss.r', 'kkkkk', '.kkk.']
WHALE = {True: [
    'pp...pp...............',
    'llpppll...............',
    '.lllll................',
    '..lll......ppppppp....',
    '..lll...ppplllllllpp..',
    '..llllppllllllllllllp.',
    '...llllllllllllllllllp',
    '....lllllllllllllljlll',
    '.....lllllllllllllllll',
    '......rrlllllllllllqqq',
    '.......rrrrrrrrrrrrrr.',
    '.........rrrrrrrrrr...'], False: [
    'pp..pp............',
    '.llll.............',
    '..ll....ppppppp...',
    '..ll..pplllllllpp.',
    '..lllllllllllllllp',
    '...lllllllllllljll',
    '....llllllllllllll',
    '.....rrrlllllllqqq',
    '......rrrrrrrrrrr.']}
FLUKE = {True: [
    '.ppp.........ppp.',
    'plllpp.....pplllp',
    'lllllllp.plllllll',
    'l.lllllllllllll.l',
    '....lllllllll....',
    '......lllll......',
    '......lllll......',
    '......lllll......',
    '.....lllllll.....',
    '.....lllllll.....',
    '....lllllllll....'], False: [
    'ppp.......ppp',
    'llllpp.ppllll',
    '.lllllllllll.',
    '...lllllll...',
    '.....lll.....',
    '.....lll.....',
    '.....lll.....',
    '....lllll....']}


def stamp(a, rows, x0, y0, floor=99):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in TONE and 0 <= y0 + j < min(floor, a.shape[0]) and 0 <= x0 + i < a.shape[1]:
                a[y0 + j, x0 + i] = TONE[ch]


def shot(which, art, k):
    """One shot of the film at frame k of its own time (it may be negative), as steps of the FILM ramp."""
    x0, y0, x1, y1 = PLAN[art]['film']
    h, w = y1 - y0 + 1, x1 - x0 + 1
    y, x = np.mgrid[0:h, 0:w].astype(float)
    a = np.zeros((h, w))
    sea = 17 if art else 9 if which == 0 else 10
    if which == 0:                                                     # the boat alone under the moon
        a[:] = np.interp(y, [0, sea], [2.6, 5.2])
        mx, my, r = (8.5, 6.5, 4.1) if art else (7.5, 4.5, 3.0)
        a = np.maximum(a, 9.4 * (np.hypot(x - mx, y - my) <= r))
        a[y >= sea] = np.interp(y, [sea, h], [4.2, 2.6])[y >= sea]
        for j, (c, n) in enumerate(((6, 5), (4, 3), (9, 4), (5, 7), (3, 3), (8, 5))):
            if sea + j < h:
                a[sea + j, c:c + n] = 8.6 - 0.3 * j
        bx = (15 if art else 17) + k // 4
        stamp(a, BOAT[art], bx, sea + 1 - len(BOAT[art]) + 1)
    elif which == 1:                                                   # a whale comes up beside it
        a[:] = np.interp(y, [0, sea], [3.6, 6.0])
        up = int(np.clip(k // 2, 0, 3 if art else 2))
        rows = WHALE[art]
        stamp(a, rows, 2, sea + 1 - len(rows) + 3 - up + 1, sea + 2)
        puff = ['.q.rr..', 'qrrrrq.', '.qrrrrq', '..rrrq.', '...rr..', '...rr..'] if art else ['q.rrq', '.rrrr', '..rr.']   # its breath
        stamp(a, puff, 13 if art else 10, sea + 3 - up - len(rows) + (3 if art else 2) - len(puff) + 1)
        a[(y >= sea + 2)] = np.interp(y, [sea, h], [4.2, 2.6])[y >= sea + 2]
        on = (y >= sea) & (y < sea + 2) & ~((x > 5) & (x < 24))
        a[on] = 4.4
        a[sea + 2, 4:25] = 8.0
        a[sea + (3 if art else 2), 1:9] = 7.0
        stamp(a, FAR_BOAT, 25, sea - 4)
    else:                                                              # and waves goodbye with its tail
        a[:] = np.interp(y, [0, sea], [2.4, 4.8])
        mx, my, r = (8.5, 6.5, 4.1) if art else (7.5, 4.5, 3.0)        # the same moon as in the first shot, so that it stands still in the last dissolve
        a = np.maximum(a, 9.4 * (np.hypot(x - mx, y - my) <= r))
        a[y >= sea] = np.interp(y, [sea, h], [4.2, 2.6])[y >= sea]
        down = int(np.clip(k // 4, 0, 2 if art else 1))
        rows = FLUKE[art]
        stamp(a, rows, (22 if art else 24) - len(rows[0]) // 2, sea - len(rows) + down, sea)
        a[sea, 16:29] = 8.4
        a[min(h - 1, sea + 2), 14:26] = 7.0
        stamp(a, FAR_BOAT, 6 if art else 12, sea - 4)
    return a


CUTS = ((10, 18), (27, 35), (39, 47))  # first and last frame of each dissolve


def film(art, k):
    """The film on frame k as steps: one shot, or two in a slow dissolve."""
    a = [shot(0, art, k if k < 24 else k - 48), shot(1, art, k - 14), shot(2, art, k - 30)]
    w = [1.0, 0.0, 0.0]
    for i, (s, e) in enumerate(CUTS):
        t = pk.smoothstep((k - s) / (e - s))
        if k >= s:
            w = [0.0, 0.0, 0.0]
            w[i], w[(i + 1) % 3] = 1 - t, t
    return sum(v * b for v, b in zip(w, a))


# ---- the town, the wall and the roof

TANK = [
    '...K...',
    '..KKk..',
    '.KKKkk.',
    'KKKKkkk',
    '.Wwwwv.',
    '.Wwwwv.',
    '.kkkkk.',
    '.Wwwwv.',
    '.Wwwwv.',
    '.l...l.',
    'l.....l']


def town(T, P, art, k):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, SKY, whole(s, 4))
    strings(T, P, art, k, False)
    d = 0 if art else 4
    # left: two unlike towers; right: a slim one and a low house with a water tank on its roof
    T.box(0, 13 + d, 2, 50, TOWN, 3.4)
    T.box(2, 13 + d, 2, 50, TOWN, 5.0)
    T.box(3, 21 + d, 5, 50, TOWN, 2.0)
    T.box(61, 18 + d, 63, 50, TOWN, 3.0)
    T.box(61, 18 + d, 61, 50, TOWN, 4.6)
    T.box(52, 27 + d // 2, 62, 50, TOWN, 1.6)
    T.box(52, 27 + d // 2, 62, 27 + d // 2, TOWN, 3.6)
    T.sprite(TANK, 53, 16 + d // 2, dict(K=(TOWN, 3.6), k=(TOWN, 1.6), W=(WOOD, 5.6), w=(WOOD, 3.4), v=(WOOD, 1.8), l=(TOWN, 1.4)))
    for x, y in ((0, 16), (0, 20), (1, 25), (4, 24), (3, 28), (62, 21), (63, 25), (62, 30)):
        T.dot(x, y + d, BULB, 6.0 if (x + y) % 3 else 4.6)
    for x, y in ((9, 8), (44, 9), (32, 8)) if art else ((14, 2), (50, 13), (12, 20), (59, 5), (47, 3)):
        T.dot(x, y, CREAM, 5.0)


def wall(T, P, lit):
    x0, top, x1 = P['wall']
    fx0, fy0, fx1, fy1 = P['film']
    d = np.hypot(np.maximum(0, np.maximum(fx0 - XX, XX - fx1)), np.maximum(0, np.maximum(fy0 - YY, YY - fy1)))
    s = 3.8 + 2.4 * np.exp(-(d / 4.5) ** 2) + 0.4 * lit
    s = s - 1.3 * ((YY - top) % 3 == 0)                                # the courses
    T.put((XX >= x0) & (XX <= x1) & (YY >= top) & (YY < P['rail'] + 6), BRICK, whole(s, 2))
    T.box(x0 - 1, top, x1 + 1, top, BRICK, 7.6)                        # the coping
    T.box(x0 + 2, top - 4, x0 + 6, top - 1, BRICK, 3.4)                # a chimney
    T.box(x0 + 2, top - 4, x0 + 6, top - 4, BRICK, 5.6)


def roof(T, P, lit):
    r = P['rail']
    T.box(0, r, 63, r, BRICK, 7.4)
    T.box(0, r + 1, 63, r + 4, BRICK, 2.4)
    T.put(YY >= r + 5, DECK, whole(np.interp(YY, [r + 5, r + 12, 63], [4.6, 4.0, 3.0]) - 0.8 * ((YY - r) % 4 == 0), 2))


# ---- things on the roof

CART = [
    '.CCCCCCCCC',
    'CYCYCYCYCY',
    'GggggggggG',
    'GgggPgggGG',
    'GgPPPpgPgG',
    'GPPpPPPpPG',
    'GPpPPPpPPG',
    'CCCCCCCCCC',
    'cccccccccc',
    'cccccccccc',
    'cccccccccc',
    'cccccccccc',
    'dddddddddd',
    '.k.....k..']
PROJECTOR = [
    '..mmmm....',
    '.moooom...',
    'moooooom..',
    'moohhoom..',
    'moohhoommm',
    'moooooomoo',
    '.moooomohh',
    '..mmmm.moo',
    '...ee..emm',
    'Leggggggge',
    'Leggggygge',
    'legggggggd',
    '..dddddddd']
BOX = [                                # a window box on the parapet
    '.l..r.ll..l',
    'lLllLlLrlLl',
    'bbbbbbbbbbb']
CLOTH = [
    'tttttttttttt',
    'TTTTTTTTTTTT',
    'uTTuTTTuTTTu',
    'uTTuTTTuTTTu',
    'uTTuTTTuTTTu',
    'uTTuTTTuTTTu',
    'uTTuTTTuTTTu']


def furniture(T, P, k):
    d = P['mid']
    T.sprite(CART, 0, 31 + d, dict(C=(CORAL, 5.4), Y=(CREAM, 8.4), G=(GOLD, 5.6), g=(BULB, 5.6), P=(CREAM, 9.6), p=(GOLD, 7.4), c=(CORAL, 3.0), d=(CORAL, 1.8), k=(WOOD, 1.0)))
    T.sprite(BOX, 30, P['rail'] - (2 if P['mid'] == 0 else 1), dict(l=(LEAF, 4.4), L=(LEAF, 6.0), r=(CORAL, 6.4), b=(WOOD, 2.6)))
    x, y = P['lens']
    T.sprite(CLOTH, x - 1, y + 3, dict(t=(TEAL, 6.0), T=(TEAL, 3.4), u=(TEAL, 2.4)))
    T.sprite(PROJECTOR, x, y - 10, dict(m=(CREAM, 7.0), o=(WOOD, 1.0), h=(CREAM, 5.0), e=(CREAM, 4.4), g=(CREAM, 3.0), d=(CREAM, 1.4), y=(BULB, 6.6), L=(FILM, 10.0), l=(FILM, 7.0)))
    cx, cy = x + 3, y - 7                                              # one spoke of the reel, an eighth of a turn every six frames
    dx, dy = ((2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1))[k // 6]
    for a, b in ((dx, dy), (-dx, -dy)):
        T.dot(cx + a + (a > 0), cy + b + (b > 0), CREAM, 4.0)


# ---- the audience. R is the film's light on an edge; it follows the film

def ink(lit, **more):
    out = dict(R=(FILM, 5.0 + 1.6 * lit), w=(WOOD, 5.0), W=(WOOD, 7.0), v=(WOOD, 2.6))
    out.update(more)
    return out


BRAID = [                              # in a deckchair, from behind: a long plait
    '...RRRR...',
    '..RhhhhR..',
    '..hhhhhh..',
    '..hhhhhh..',
    '..hhhhhh..',
    '...zhhz...',
    '.RcchHccR.',
    'WWWWhhWWWW',
    'wxxyHhyxxw',
    'wxxyhHyxxw',
    '.wxxhyyxxw',
    '.wxxyyyxxw',
    '.wxxyyxxyw',
    '.v......v.',
    'v........v']
BLOND = [                              # and short fair hair
    '...RRRR...',
    '..RhhhhR..',
    '..hhhhhh..',
    '.shHhhhHs.',
    '..hHhhHh..',
    '...szzs...',
    '.RccccccR.',
    'WWWWWWWWWW',
    'wxxyyyxxyw',
    'wxxyyyxxyw',
    'wxxyyxxyw.',
    'wxxyyxxyw.',
    'wxyyyxxyw.',
    '.v......v.',
    'v........v']
PAIR = {0: [                           # on cushions: long auburn hair, and his arm round her
    '....RRRRR....RRRR....',
    '...RhhhhhR..RkkkkR...',
    '...hhhhhhh..kkkkkk...',
    '..hhhhhhhhh.kkkkkk...',
    '..hhhhhHhhhskkkkkks..',
    '..hhhHhhHhh..kkkk....',
    '..hhhHhhhHh..zzzz....',
    '.RmhhhHhhHhTTTTTTTTR.',
    'RmmhhhHhhhtTTTTTTTTTR',
    'sssmhhhhhhtTTTTTTTTTT',
    'ssmmhhhhhmtTTTTTTTTTT',
    'mmmmmhhhmmuTTTTTTTTTT',
    'mmmmmmmmmnuTTTTTTTTTT',
    'nmmmmmmmmnuTTTTTTTTTu',
    'nnmmmmmmnnuuTTTTTTTuu',
    'QQQQQQQQQQQPPPPPPPPPP',
    'qqqqqqqqqqqpppppppppp',
    'qqqqqqqqqqqpppppppppp'], 1: [
    '.............RRRR....',
    '.....RRRRR..RkkkkR...',
    '....RhhhhhR.kkkkkk...',
    '....hhhhhhhhkkkkkk...',
    '...hhhhhhhhhkkkkkks..',
    '...hhhhhhHhh.kkkk....',
    '...hhhHhhHhh.zzzz....',
    '..RhhhHhhhHhTTTTTTTR.',
    'RmmhhhhHhhhTTTTTTTTTR',
    'sssmhhhhhhtTTTTTTTTTT',
    'ssmmhhhhhmtTTTTTTTTTT',
    'mmmmmhhhmmuTTTTTTTTTT',
    'mmmmmmmmmnuTTTTTTTTTT',
    'nmmmmmmmmnuTTTTTTTTTu',
    'nnmmmmmmnnuuTTTTTTTuu',
    'QQQQQQQQQQQPPPPPPPPPP',
    'qqqqqqqqqqqpppppppppp',
    'qqqqqqqqqqqpppppppppp']}
GRAN = {0: [                           # silver hair in a bun, a bowl of popcorn on her knees
    '....hhRR..........',
    'nn.hhhhhhR........',
    'nnhhhhhhSS........',
    'nnhhhhsseS........',
    '..hhhhsssSS.......',
    '...hhhssSS........',
    '....zzzsS.........',
    '.Wxcccczz.........',
    '.WxxccccccR.......',
    '..wxxccccccR.pPp..',
    '..wyxxccccccPPpPP.',
    '...wyxccccssQOQOQ.',
    '...wyyxcccccsOQOtt',
    '....wyyxxtttttttttt',
    '....wwyyyxxxttttttt',
    '.....wwwyyyxxxwwttt',
    '....v...wwwwwww.ttt',
    '...v..........v..tt',
    '..v............v.oo'], 1: [
    '....hhRR..........',
    'nn.hhhhhhR........',
    'nnhhhhhhSS........',
    'nnhhhhsseS........',
    '..hhhhsssSS.......',
    '...hhhssSsP.......',
    '....zzzsSss.......',
    '.Wxcccczz.CC......',
    '.WxxcccccccC......',
    '..wxxccccccc.pPp..',
    '..wyxxcccc..PPpPP.',
    '...wyxcccccsQOQOQ.',
    '...wyyxcccccsOQOtt',
    '....wyyxxtttttttttt',
    '....wwyyyxxxttttttt',
    '.....wwwyyyxxxwwttt',
    '....v...wwwwwww.ttt',
    '...v..........v..tt',
    '..v............v.oo']}
DAD = {0: [                            # a bearded father, the child on his lap
    '..............RRkkk....',
    '.............RkkkkkkK..',
    '.............SSskkkkk..',
    '.............SessskkK..',
    '.......RRR..SSsssskk...',
    '......RffffF.Sbbssk....',
    '.....RfffffF.bbbbz.....',
    '.....SSsffff..zzgggxW.',
    '.....SessffF.ggggggxxW.',
    '....SSsssfF.ggggggggxw.',
    '.....SSssYYgggggggxxw..',
    '......RYYYYYggggggyxw..',
    '......YYYYYYssggggyxw..',
    '.......YYYYgsssggxyw...',
    '......jjjjjjjjgggxyw...',
    '.....jjjjjjjjjjyyxw....',
    '.....jjwwxxxyyyyxw.....',
    '.....jj.wwwwwwww..v....',
    '....ooo.v..........v...'], 1: [
    '..............RRkkk....',
    '.............RkkkkkkK..',
    '.............SSskkkkk..',
    '.............SessskkK..',
    '......RRRR..SSsssskk...',
    '.....SfffffF.Sbbssk....',
    'S...SSsfffff.bbbbz.....',
    'SS..SessffffF.zzgggxW.',
    '.SS.SSsssffF.ggggggxxW.',
    '..SS.SSssfF.ggggggggxw.',
    '...SY...YYYgggggggxxw..',
    '....YYYYYYYYggggggyxw..',
    '.....YYYYYYYssggggyxw..',
    '.......YYYYgsssggxyw...',
    '......jjjjjjjjgggxyw...',
    '.....jjjjjjjjjjyyxw....',
    '.....jjwwxxxyyyyxw.....',
    '.....jj.wwwwwwww..v....',
    '....ooo.v..........v...']}
GUEST = {0: [                          # at the cart with a striped bucket
    '..kkkk..',
    '.kkkkkk.',
    '.kkksSk.',
    '.kkkseS.',
    '..kssSS.',
    '...zzs..',
    '..cccc..',
    '.ccccccR',
    '.cccccCR',
    '.cccPpPR',
    '.ccsQOQR',
    '..ccQOQ.',
    '..jjjj..',
    '..jjjj..',
    '..jjjj..',
    '..jj.jj.',
    '..jj.jj.',
    '..jj.jj.',
    '..oo.ooo']}


def audience(T, P, k, lit):
    m, n = P['mid'], P['near']
    T.sprite(GUEST[0], 10, 31 + m, ink(lit, k=(HAIR, 0.6), s=(SKIN, 3.8), S=(SKIN, 5.0), z=(SKIN, 2.8), e=(HAIR, 0.0), c=(GOLD, 5.8), C=(GOLD, 7.0), j=(TEAL, 4.0), o=(CREAM, 6.0),
                                              P=(CREAM, 9.4), p=(GOLD, 7.4), Q=(CORAL, 4.6), O=(CREAM, 8.4)))
    T.sprite(BRAID, 19, 36 + m, ink(lit, h=(HAIR, 0.8), H=(HAIR, 2.4), z=(SKIN, 4.4), c=(CREAM, 6.4), x=(CORAL, 4.8), y=(CREAM, 7.4)))
    T.sprite(BLOND, 42, 36 + m, ink(lit, h=(HAIR, 9.0), H=(HAIR, 7.8), s=(SKIN, 6.6), z=(SKIN, 5.0), c=(LILAC, 4.4), x=(TEAL, 4.8), y=(CREAM, 7.4)))
    lean = 1 if 16 <= k < 42 else 0
    T.sprite(GRAN[1 if k in (7, 8, 9, 10, 11, 25, 26, 27, 28, 29) else 0], 0, 45 + n, ink(lit, h=(CREAM, 5.6), n=(CREAM, 4.4), s=(SKIN, 4.6), S=(SKIN, 6.4), e=(HAIR, 0.4), z=(SKIN, 3.8), c=(LILAC, 4.6), C=(LILAC, 6.0), x=(TEAL, 5.0), y=(CREAM, 7.4),
                                              t=(TOWN, 5.0), P=(CREAM, 9.4), p=(GOLD, 7.4), Q=(CORAL, 4.6), O=(CREAM, 8.4), o=(CORAL, 4.4)))
    T.sprite(DAD[1 if 19 <= k < 37 else 0], 41, 45 + n, ink(lit, k=(HAIR, 1.6), K=(HAIR, 2.6), s=(SKIN, 6.0), S=(SKIN, 7.4), e=(HAIR, 0.2), b=(HAIR, 1.6), z=(SKIN, 4.6), g=(LEAF, 4.6), f=(HAIR, 3.6), F=(HAIR, 4.6), Y=(GOLD, 6.0),
                                              j=(TOWN, 4.6), x=(CORAL, 4.8), y=(CREAM, 7.4), o=(CREAM, 6.4)))
    T.sprite(PAIR[lean], 22, 46 + n, ink(lit, h=(HAIR, 5.0), k=(HAIR, 0.8), s=(SKIN, 2.8), z=(SKIN, 2.4), m=(CORAL, 4.8), n=(CORAL, 3.6), H=(HAIR, 5.7), T=(TEAL, 4.4), t=(TEAL, 5.4), u=(TEAL, 3.4), q=(GOLD, 3.2), Q=(GOLD, 4.8), p=(LILAC, 2.6), P=(LILAC, 4.0)))


# ---- strings of bulbs: level ends and a shallow sag

STRINGS = {True: (((-4, 1), (31, 1), 4.0), ((31, 1), (68, 1), 4.2)), False: (((-8, 19), (71, 19), 8.0),)}
RAILS = ((-3, 30, 2.4), (30, 66, 2.4))  # and two along the parapet


def strings(T, P, art, k, rail):
    n = 2 * rail
    for (x0, y0), (x1, y1), sag in tuple(((a, P['rail'] + 1), (b, P['rail'] + 1), c) for a, b, c in RAILS) if rail else STRINGS[art]:
        for x in range(max(0, x0), min(63, x1) + 1):
            t = (x - x0) / (x1 - x0)
            y = int(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t) + 0.5)
            T.dot(x, y, TOWN, 1.0)
            if x % 5 == 2:
                still = not art and 9 <= x <= 55 and y + 1 < 28
                T.dot(x, y + 1, BULB, 7.4 + (0 if still else 1.8 * pk.bump(k / FRAMES - (n % 4) / 4, 0.75)))
                n += 1


MOON = ['..mm', '.mm.', 'mm..', 'mm..', 'mmm.', '.mmm']


def moon(T, art):
    T.sprite(MOON, *((55, 9) if art else (3, 8)), dict(m=(CREAM, 8.6)))


def beam(im, P):
    """The projector's light in the air: a steady wedge from the lens to the picture, in two close tones."""
    lx, ly = P['lens']
    x0, y0, x1, y1 = P['film']
    t = (lx - XX) / (lx - x1)                                          # 0 at the lens, 1 at the picture's near edge
    up, low = ly + (y0 + 1 - ly) * t, ly + 0.6 + (y1 - ly) * t
    on = (t >= 0) & (XX > x1) & (YY >= up) & (YY <= low)
    core = on & (YY >= up + 0.25 * (low - up)) & (YY <= low - 0.15 * (low - up))
    for mask, a in ((on, 0.16), (core, 0.12)):
        im[mask] = im[mask] * (1 - a) + np.array([176, 204, 250.0]) * a


def picture(art, k=0):
    P = PLAN[art]
    f = film(art, k)
    lit = float(np.clip((f.mean() - 3.95) / 0.55, 0, 1))
    T = Tones()
    town(T, P, art, k)
    moon(T, art)
    wall(T, P, lit)
    im = np.zeros((N, N, 3))
    T.lay(im)
    x0, y0, x1, y1 = P['film']
    h, w = f.shape
    gy, gx = np.mgrid[0:h, 0:w]
    edge = np.minimum(np.minimum(gx, w - 1 - gx), np.minimum(gy, h - 1 - gy))
    a = np.where(edge == 0, 0.5, np.where(edge == 1, 0.85, 1.0))[..., None]
    s = f - 0.6 * ((gy + y0 - P['wall'][1]) % 3 == 2)                  # the wall's courses go on through the picture
    im[y0:y1 + 1, x0:x1 + 1] = im[y0:y1 + 1, x0:x1 + 1] * (1 - a) + colours(FILM, whole(s, 4)) * a
    beam(im, P)
    U = Tones()
    U.put(YY >= P['rail'], DECK, 1.0)
    roof(U, P, lit)
    strings(U, P, art, k, True)
    furniture(U, P, k)
    audience(U, P, k, lit)
    U.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'cinema')


def ground():
    """The face's sky as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'night': ground()})
    pk.finish(problems, code)
