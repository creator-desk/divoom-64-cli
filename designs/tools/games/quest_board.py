"""quest-board: Quest Board, a tavern's notice board from a quest game of our own (Games II, undated).

The picture. A big wooden board hangs on a warm plaster wall between slanting timbers, lit by a hanging
lantern. The notes pinned to it differ in size, colour and tilt, and each has one picture and no
words: a grumpy green slime, a lost orange cat, a dragon asleep with a bubble at its nose, a giant
mushroom with a tiny visitor, a pie with a bite gone, and a castle whose smoke winds up like a snail.
Squiggles stand for the writing and a row of coins for the reward. On the table in front: a round loaf,
a stub of candle and a wooden mug of foam.

The story, once a loop (48 frames at 200 ms):
- the slime blinks and sticks out its tongue, the cat looks left and right out of its note, and the
  dragon's bubble swells, pops, and wakes one eye;
- a hand in a green sleeve comes up and hesitates over the dragon, which shakes its head; moves on to
  the slime, which ducks behind its paper and peeps over the top; and takes the cat, which beams;
- the real cat strolls in behind the mug, sits down and looks up at the empty place. The hand comes
  back to scratch it behind the ear, and the cat hops off over the table's edge;
- so the cat is lost again, and the hand pins the same note back up: the board is as it was.

How it keeps calm: everything moves to a beat of three frames, two that may change and one that holds
(see the tables below), so no pixel goes there, back and there again within half a second, and shapes
keep their whole outline while they move. The light swells by a shade or two once a loop.

The face keeps the clock on the plain plaster with the lantern in the corner, and three notes below; the
art version has the whole board and all six. The lower three notes and the table are the same in both."""
import math
import os
import sys
from dataclasses import dataclass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import games_kit as gk  # noqa: E402
from games_kit import C, N, mix, rgb, hexc, noise, near_calm  # noqa: E402

SLUG = 'quest-board'
FRAMES = 48
SPEED = 200
META = {"title": "Quest Board", "category": "creative",
        "description": "A tavern notice board by lantern light: a hand passes over the dragon and the slime "
                       "and picks the lost cat, who strolls in for a scratch. "
                       "#questboard #retrogaming #pixelart"}
# The clock and date in dark ink: this face is warm, pale plaster, not the series' black.
TEXT = ('#260A2A', '#5C0A1E')

# ---- colours

PLASTER = '#F8CD8A'
TIMBER = ['#2C1418', '#4A2420', '#6E3A28', '#94563A']
BOARD = ['#3A1A1C', '#5A2C22', '#74402A', '#8A5032']
FRAME = ['#40201C', '#8C4C28', '#BE7638', '#E8A858']
TABLE = ['#341618', '#6A3422', '#9A5630', '#C67E42', '#EEB066']
INK = '#2A1020'

PAL = {
    'k': INK, 'w': '#FFFFFF', 'x': '#FFF4DC',
    'e': '#14502E', 'g': '#38B848', 'G': '#92F060', 'd': '#1E8640', 'p': '#FF6C94', 'P': '#D83C70',          # slime
    'o': '#F8861E', 'O': '#C4501A', 'y': '#FFB84C', 'n': '#FF7C8C', 'E': '#F4FFC8',                            # cat
    'v': '#7A5CE8', 'V': '#A890FF', 'u': '#4E36B0', 'U': '#33207C', 'Y': '#FFD860', 'h': '#FFF0B0', 'W': '#E85C98', 'm': '#B03878',   # dragon
    'r': '#E83A4C', 'R': '#FF7A6C', 'q': '#A01C40', 'c': '#FFE6B4', 'C': '#D8A870', 'B': '#3468D8', 'f': '#F0B080',
    's': '#8C86B8', 'S': '#BCB8E0', 't': '#5C5490', 'T': '#4A4048', 'z': '#7C6890', 'Z': '#A890B4',
    'a': '#E89C3C', 'A': '#FFC868', 'b': '#A85C22', 'j': '#7C2A78', 'J': '#B84CA0', 'i': '#4C90C8', 'I': '#88CCF0',
}
COIN, COIN_DK = '#FFC020', '#A85808'

# ---- when things happen (frames)
# Everything moves to one beat of three frames: things may change on its first and second frame and
# hold still on the third, so no pixel goes there, back and there again in under 0.6 s.

BLINK = (1, 3)
TONGUE = (3, 7)
LOOKS = {0: 'front', 4: 'left', 7: 'right', 10: 'front', 21: 'glad', 27: 'front'}
BUBBLE = {0: 3, 3: 4, 6: 5, 9: 0, 24: 1, 27: 2, 31: 3, 34: 2, 37: 1, 42: 2, 46: 3}      # its size: it swells and pops at 9
EYE = (10, 19)                                                         # the dragon's one eye is open
SHAKE = {0: 0, 13: -1, 15: 1, 18: 0}
HIDE, PEEK = (16, 25), 19                                              # the slime behind its paper
PULL, GONE, BACK, PINNED = 24, 27, 42, 43                              # the cat's note off its pin, and up again
SIT, PURR, HOP = 30, 33, 39                                            # the real cat
STROLL = {24: 58, 25: 53, 27: 47, 28: 42}
LEAPS = {39: (31, 45), 40: (23, 54), 42: None}
# the hand: (x, y, pose), or None out of sight
HAND = {0: None, 9: (43, 55, 'reach'), 10: (43, 46, 'reach'), 12: (43, 45, 'reach'), 15: (27, 48, 'reach'), 16: (8, 46, 'reach'),
        18: (7, 45, 'reach'), 21: (17, 46, 'reach'), 22: (25, 41, 'pinch'), 24: (25, 47, 'pinch'), 25: (25, 58, 'pinch'), 27: None,
        31: (46, 56, 'scratch'), 33: (46, 46, 'scratch'), 34: (46, 47, 'scratch'), 36: (46, 46, 'scratch'),
        37: (46, 56, 'scratch'), 39: None,
        42: (25, 50, 'pinch'), 43: (25, 41, 'pinch'), 45: (25, 47, 'reach'), 46: (25, 57, 'reach')}


def at(table, k):
    return table[max(f for f in table if f <= k)]


def rows(f, x0, y0, art, flip=False):
    """Print a sprite of PAL's letters into frame f."""
    w = max(len(r) for r in art)
    for j, row in enumerate(art):
        for i, ch in enumerate(row):
            if ch not in '. ':
                f[(x0 + (w - 1 - i if flip else i), y0 + j)] = PAL[ch]


# ---- the pictures on the notes

SLIME = ["....eeeee....",
         "..eeGGgggee..",
         ".eGwGgggggde.",
         "eGkkgggggkkde",
         "eGGkkggkkggde",
         "eGwwkggkwwgde",
         "eGwwkggkwwgde",
         "egggkkkkkggde",
         "egdkgggggkdde",
         ".eddddddddde.",
         "..eeeeeeeee.."]
SLIME_BLINK = {5: "eGgggggggggde", 6: "eGkkkggkkkgde"}
SLIME_TONGUE = {7: "egkkkkkkkkgde", 8: "egdgpppppgdde", 9: ".edddpPpddde.", 10: "..eeepppeee.."}

CAT = ["o.......o...",
       "yo.....oy...",
       "yooOoOooy...",
       "ooooooooo...",
       "oEEoooEEo.oo",
       "oEEoooEEo..o",
       "oowwnwwoo..o",
       ".oowwwoo..oo",
       "..ooooooooo.",
       ".oowwwooOoo.",
       ".oowwwooooO.",
       "..xx.xxoooo."]


def cat_face(look):
    """The cat on the note: its eyes left, right or ahead, or shut with delight."""
    r = [list(a) for a in CAT]
    if look == 'glad':
        r[4] = list("okkoookko.oo")
        r[5] = list("ooooooooo..o")
        r[6] = list("nowwnwwon..o")
        r[7] = list(".owpppwo..oo")
        return [''.join(a) for a in r]
    for x0 in (1, 6):
        px = {'left': x0, 'right': x0 + 1, 'front': x0 + (x0 == 1)}[look]
        r[4][px] = r[5][px] = 'k'
    return [''.join(a) for a in r]


DRAGON_BODY = [".......mm.........",
               ".......mWmm.......",
               "........mWmWm.Y...",
               "........mWWmWWmY..",
               ".........mWmWWWm..",
               "........vmWWmWmWmu",
               ".......uvvmWmvmvmu",
               ".......uvvmmvvvvvu",
               ".......uYvvvvvuvvu",
               "...uuuuuYYvvvuvvvu",
               "..hvvvvvvvvvvvvvu."]
DRAGON_HEAD = ["......hh..",
               "....uu.hh.",
               ".uuuVVuuh.",
               "uVVVvvvvvu",
               "uUvvvkkkvu",
               "uvvvvvvvvu",
               "uUUUUvvvu.",
               ".uuuuuuu.."]
DRAGON_EYE = {3: "uVVVvYYYvu", 4: "uUvvvYkYvu", 5: "uvvvvYkYvu"}

MUSHROOM = [".....mmmm.....",
            "...mmnnWWWm...",
            "..mnnWWYYWWm..",
            ".mnYYWWYYWWWm.",
            ".mWYYWWWWWYWm.",
            "mWWWWWWWWWYYWm",
            "mmWWWYYWWWWWmm",
            ".bxcxcxcxcxcb.",
            "....xccCb.....",
            "....xcccb.B...",
            "....xcccb.f...",
            "...xxccCb.BB.."]

PIE = ["...bbbbb......",
       ".baAAAbaj.....",
       "baAbAAAaJj....",
       "bAAAAAbAaJjj..",
       "aAbAAAAAAaJJjb",
       "aAAAbAAAbAAaab",
       "baaaaaaaaaaaab",
       ".iIIiIIiIIiIi.",
       "..iiiiiiiiii.."]

CASTLE = ["..B.............",
          "..BB............",
          ".BBBB...........",
          "BBBBBB.......B..",
          ".SsstS.S....BBB.",
          ".Skst.SsSsSBBBBB",
          ".SkstSsssssSSst.",
          ".SsstSskkksSkst.",
          ".SsstSkkkkkSsst.",
          ".SsstSkkkkkSsst."]
CASTLE[4] = ".Ssst..S....BBB."
# a puffing curl of smoke from the small tower, wound up like a snail
CURL = {'z': ["..zzzzz.",
              ".z.....z",
              "z..zzz.z",
              "z.z..z.z",
              "z.zz...z",
              "z..zzzz.",
              ".z......",
              "..zz....",
              "....z..."]}['z']


# ---- the notes: where, how large, how they hang, their paper

@dataclass
class Note:
    """One sheet on the board. tilt and lean: how far it hangs askew, in pixels over its width and its
    height; coin_at: where its reward's coins start; write: where its writing starts and how
    wide it is."""
    name: str
    x: int
    y: int
    w: int
    h: int
    tilt: float
    lean: float
    paper: str
    pin: str
    coins: int
    coin_at: tuple
    write: tuple

    def spot(self, i, j):
        """The panel pixel of the paper's pixel (i, j): the sheet hangs a little askew."""
        down = j + round(self.tilt * (i / (self.w - 1) - 0.5))
        return self.x + i + round(self.lean * (down / (self.h - 1) - 0.5)), self.y + down


def notes(art):
    low = [Note('slime', 4, 31, 16, 18, -1.2, 1.2, '#FFF0B8', '#E8304C', 2, (10, 15), (2, 15, 6)),
           Note('cat', 22, 30, 16, 18, 1.2, 0, '#BFE8F4', '#FFC020', 3, (6, 15), (1, 15, 4)),
           Note('dragon', 40, 31, 20, 17, 1.4, -1.2, '#FFDDB4', '#2C9CE0', 4, (7, 14), (2, 14, 4))]
    if not art:
        return low
    return [Note('mushroom', 5, 11, 16, 18, 1.4, -1.2, '#CDEFC0', '#2C9CE0', 2, (10, 15), (2, 16, 6)),
            Note('pie', 23, 12, 15, 15, -1.2, 1.2, '#E4D4FA', '#38B848', 1, (9, 12), (2, 12, 5)),
            Note('castle', 41, 12, 18, 18, -1.2, 0, '#FFC8CC', '#FFC020', 3, (8, 15), (2, 15, 5))] + low


def sheet(f, n, dy=0, lift=0):
    """A note's paper and its shadow, its writing and its reward; lift: its lower corner in the draught."""
    px = {}
    for j in range(n.h):
        for i in range(n.w):
            c = n.paper
            if j == 0 or i == 0:
                c = mix(c, '#FFFFFF', 0.45)
            elif j == n.h - 1 or i == n.w - 1:
                c = mix(c, '#A05048', 0.32)
            a, b = (n.w - 1 - i), (n.h - 1 - j)
            if lift and a + b < 3:
                if a + b < 2:
                    continue
                c = mix(n.paper, '#8C4048', 0.45)
            elif lift and a + b == 3:
                c = '#FFFFFF'
            x, y = n.spot(i, j)
            px[(x, y + dy)] = c
    for (x, y) in px:
        for q in ((x + 1, y + 1), (x, y + 1)):
            if q not in px and q in f:
                f[q] = mix(f[q], '#14060C', 0.6)
    f.update(px)
    x0, y0, w = n.write
    for i in range(w):
        x, y = n.spot(x0 + i, y0 + (i % 4 > 1))
        f[(x, y + dy)] = mix(n.paper, '#6A3840', 0.62)
    cx, cy = n.coin_at
    for m in range(n.coins):
        for a, b, c in ((0, 0, COIN), (1, 0, COIN), (0, 1, COIN), (1, 1, COIN_DK)):
            x, y = n.spot(cx + m * 3 + a, cy + b)
            f[(x, y + dy)] = c


def pin(f, n):
    x, y = n.spot(n.w // 2 - 1, 1)
    for a, b, c in ((0, 0, mix(n.pin, '#FFFFFF', 0.7)), (1, 0, n.pin), (0, 1, n.pin), (1, 1, mix(n.pin, INK, 0.45))):
        f[(x + a, y + b)] = c


def patched(art, change):
    return [change.get(j, row) for j, row in enumerate(art)]


def picture(f, n, k, dy=0):
    x, y = n.x, n.y + dy
    if n.name == 'slime':
        if HIDE[0] <= k < HIDE[1]:
            return
        s = patched(SLIME, SLIME_BLINK if BLINK[0] <= k < BLINK[1] else SLIME_TONGUE if TONGUE[0] <= k < TONGUE[1] else {})
        rows(f, x + 1, y + 4, s)
    elif n.name == 'cat':
        rows(f, x + 2, y + 3, cat_face(at(LOOKS, k)))
    elif n.name == 'dragon':
        rows(f, x + 1, y + 3, DRAGON_BODY)
        rows(f, x + 1 + at(SHAKE, k), y + 6, patched(DRAGON_HEAD, DRAGON_EYE if EYE[0] <= k < EYE[1] else {}))
        bubble(f, x + 2, y + 9, at(BUBBLE, k), k)
    elif n.name == 'mushroom':
        rows(f, x + 1, y + 2, MUSHROOM)
    elif n.name == 'pie':
        rows(f, x + 1, y + 3, PIE)
    elif n.name == 'castle':
        rows(f, x + 1, y + 5, CASTLE)
        rows(f, x + 8, y + 1, CURL)


BUBBLES = {1: ["iI", "ii"], 2: [".i.", "iwi", ".i."], 3: [".ii.", "iwIi", "iIIi", ".ii."],
           4: [".iii.", "iwwIi", "iwIIi", "iIIIi", ".iii."],
           5: ["..ii..", ".iwIi.", "iwwIIi", "iwIIIi", ".iIIi.", "..ii.."]}


def bubble(f, nx, ny, size, k):
    """The bubble at the sleeping dragon's nose; (nx, ny) is the nostril."""
    if size:
        b = BUBBLES[size]
        rows(f, nx - 1 - (size > 4), ny - len(b), b)
    elif k < 12:
        for a, b in ((-1, -5), (2, -6), (4, -4), (-1, -2)):
            f[(nx + a, ny + b)] = PAL['i']


def peeking(f, n, k):
    """The slime's crown and eyes over the top of its paper."""
    if PEEK <= k < HIDE[1]:
        rows(f, n.x + 3, n.y - 3, [".eeeeeee.", "eGwkgwkge", "eGwkgwkge", "eGgggggde"])


# ---- the room

def beam(f, ax, ay, bx, by, half):
    """A timber at a slant, lit along its upper edge."""
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    if ux < 0:
        ux, uy = -ux, -uy
    for y in range(N):
        for x in range(N):
            v = -(x - ax) * uy + (y - ay) * ux
            if abs(v) <= half and 0 <= y:
                f[(x, y)] = TIMBER[3] if v < -half + 1.1 else TIMBER[1] if v > half - 1.1 else TIMBER[2]


def room(art):
    f = {(x, y): PLASTER for y in range(N) for x in range(N)}
    top = 8 if art else 27
    if art:
        beam(f, -2, 12, 12, -2, 2.2)
        beam(f, 51, -2, 65, 12, 2.2)
    else:
        beam(f, -2, 22, 10, -2, 2.2)
    for x in range(N):                                   # the ceiling beam
        for y, c in enumerate((TIMBER[1], TIMBER[2], TIMBER[0])):
            f[(x, y)] = c
    # the board: wide planks in a round-edged frame
    for y in range(top, 54):
        for x in range(1, 63):
            if y < top + 2:
                c = FRAME[3] if y == top else FRAME[1]
            elif y > 51:
                c = FRAME[2] if y == 52 else FRAME[0]
            elif x < 3:
                c = FRAME[3] if x == 1 else FRAME[1]
            elif x > 60:
                c = FRAME[2] if x == 61 else FRAME[0]
            else:
                p, r = divmod(y + 3, 8)
                g = noise((x + p * 7) // 6, y, 4)
                c = BOARD[0] if r == 0 else BOARD[3] if r == 1 else BOARD[1] if g > 0.7 else BOARD[2]
                if y == top + 2 or x == 3:
                    c = BOARD[0]
            f[(x, y)] = c
    for x in range(1, 63):                              # the board's shadow on the wall behind the table
        f[(x, 54)] = mix(PLASTER, '#6A2C28', 0.55)
    table(f)
    return f


def table(f):
    for x in range(N):
        for y in range(55, N):
            g = noise(x // 7, y, 12)
            f[(x, y)] = (TABLE[4] if y == 55 else TABLE[3] if y < 59 and g < 0.7 else TABLE[2] if y < 59 else
                         TABLE[4] if y == 59 else TABLE[1] if g < 0.65 else TABLE[0])


LANTERN = ["....kk....",
           "...k..k...",
           "....kk....",
           "...1221...",
           "..122221..",
           ".11111111.",
           "..3YYYY3..",
           ".3YYYwYY3.",
           ".3YYwwYY3.",
           ".3YwwwwY3.",
           ".3YwwwwY3.",
           "..3wwww3..",
           ".12222221.",
           "..111111.."]
LAMP_PAL = {'k': '#2A1420', '1': '#3C1C22', '2': '#8A4E30', '3': '#F08A20', 'Y': '#FFCE48', 'w': '#FFFBD8'}


def swing(k):
    return 1 if 6 <= k < 18 or 30 <= k < 42 else 0


def lantern(f, art, k):
    x0, y0 = (34, 0) if art else (55, 2)
    if not art:
        f[(59, 2)] = f[(60, 2)] = INK
    for j, row in enumerate(LANTERN):
        s = swing(k) if j > 4 else 0
        for i, ch in enumerate(row):
            q = (x0 + i + s - (0 if art else 1), y0 + j)
            if ch != '.' and (art or q[0] >= 55) and q[0] < N:
                f[q] = LAMP_PAL[ch]


LOAF = ["....bbbbb....",
        "..baaAAAaab..",
        ".baxAaaxAaab.",
        "baaAxaaAxaaab",
        "baaaAxaaAxaab",
        "baaaaaaaaaabb",
        ".bbaaaaaabbb.",
        "..bbbbbbbbb.."]
MUG = ["..xxwwxx....",
       ".xwwwwwwx...",
       "xwwwwxwwwx..",
       "xxwxxwwxwxaa",
       ".bAabxabbb.a",
       ".bxabaabb..a",
       ".TSsTssTT..a",
       ".bAabaabb..a",
       ".bAabaabbaa.",
       ".bAabaabb...",
       ".TSsTssTT...",
       ".bbbbbbbb..."]
CANDLE = ["xxccC", "xcccC", "xccCC", "xcccC"]


def still_life(f, k):
    shadow = mix(TABLE[2], TABLE[0], 0.45)
    for a, b in ((2, 15), (18, 24), (51, 62)):
        for x in range(a, b):
            f[(x, 58)] = shadow
    rows(f, 1, 50, LOAF)
    rows(f, 51, 46, MUG)
    rows(f, 19, 54, CANDLE)
    f.update({(x, 58): '#E0A850' for x in range(18, 25)})
    lean = 1 if 9 <= k < 21 or 33 <= k < 45 else 0
    for j, row in enumerate(("..o..", ".oyo.", ".oYo.", ".oYo.", "..y..")):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(19 + i - lean * (j == 0), 49 + j)] = {'o': '#FF9A28', 'y': '#FFD050', 'Y': '#FFF8D0'}[ch]


# ---- the real cat

WALK = [["o...o.......oo",
         "oo.oo........o",
         "oOoOoo......oo",
         "okooko.....oo.",
         "owwnwoOoOoOoo.",
         ".owwwooooooooo",
         "...oooOoOoOoo.",
         "...owwwwwwooo.",
         "...oo.oo.oo.oo",
         "...x...x.x...x"],
        ["o...o........o",
         "oo.oo.......oo",
         "oOoOoo......o.",
         "okooko.....oo.",
         "owwnwoOoOoOoo.",
         ".owwwooooooooo",
         "...oooOoOoOoo.",
         "...owwwwwwooo.",
         "....ooo..ooo..",
         "....xx...xx..."]]
LEAP = ["............oo",
        "o...o......oo.",
        "oo.oo....ooo..",
        "oOoOooOoOooo..",
        "okookoooooooo.",
        "owwnwoooOo..ox",
        ".owwwoo.......",
        ".xx.xx........"]
SEAT = 38


def prowl(f, x, y, art):
    """The real cat, with a dark edge that lifts it off the paper and the wood behind it."""
    px = {}
    rows(px, x, y, art)
    for a, b in px:
        for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if q not in px and q[1] < (58 if y < 50 else N):
                f[q] = '#5A2018'
    f.update(px)


def real_cat(f, k):
    """In from the right past the mug, a sit with a look at the empty place, a scratch, and a hop
    over the table's edge."""
    if PULL <= k < SIT:
        prowl(f, at(STROLL, k), 47, WALK[(k // 3) % 2])
    elif SIT <= k < HOP:
        a = cat_face('glad' if k >= PURR else 'left')
        if k < PURR:                                     # its eyes turned up to the board
            a[4], a[5] = "okEooKEoo.oo".replace('K', 'k'), "oEEooEEoo..o"
        prowl(f, SEAT, 45, a)
    elif k >= HOP and at(LEAPS, k):
        prowl(f, *at(LEAPS, k), LEAP)


# ---- the hand

H = {'k': INK, 'f': '#F2AE7C', 'F': '#FFD0A0', 's': '#C87850', 'c': '#FFE8B8', 'C': '#D8A860', 'g': '#1E9468', 'G': '#48C88C', 'd': '#125C4C'}
REACH = ["...kkkk.....",
         "..kFfkFkk...",
         "..kFfkFfkkk.",
         "..kFfkFfkFfk",
         "kkkFfkFfkFfk",
         "FfkFfffffffk",
         "kFffffffffsk",
         ".kFfffffffsk",
         "..kfffffssk.",
         "..kkffffsk..",
         ".kcccccccCk.",
         ".kcccccccCk."]
PINCH = ["............",
         "...kkkk.....",
         "..kFFfkkkk..",
         "..kFfkFfkfk.",
         ".kFffkFfkfsk",
         ".kFffkffkfsk",
         ".kfffffffssk",
         "..kffffffsk.",
         "..kkffffsk..",
         ".kcccccccCk.",
         ".kcccccccCk."]


def hand(f, x, y, pose, flip=False):
    """The hand with its highest fingertip at row y and its wrist over column x + 6, and the sleeve below."""
    w = 12
    for j, row in enumerate(pose):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x + (w - 1 - i if flip else i), y + j)] = H[ch]
    for yy in range(y + len(pose), N):
        j = yy - y - len(pose)
        wide = 1 if j > 4 else 0
        for i, ch in enumerate("kGggggggddk" if not wide else "kGGgggggggddk"):
            f[(x + i + (0 if not wide else -1), yy)] = H[ch]
        if j in (2, 3):
            f[(x + 4 + j, yy)] = H['d']


def place_hand(f, k):
    if at(HAND, k):
        x, y, pose = at(HAND, k)
        hand(f, x, y, PINCH if pose == 'pinch' else REACH, flip=pose == 'scratch')


# ---- light

def swell(k):
    """The lantern's slow breath, once a loop, in fifths, and on the beat like everything else."""
    return round(5 * (0.5 - 0.5 * math.cos(2 * math.pi * (k // 3 * 3) / FRAMES))) / 5


def lit(c, x, y, k, art, own):
    """A colour under the lantern's light and the candle's: warm near them, dusky red-brown far off."""
    if own:
        return c
    lx, ly = (39, 9) if art else (59, 11)
    d = math.hypot(x - lx, (y - ly) * 0.9)
    a = max(0.0, 1 - d / 58)
    e = max(0.0, 1 - math.hypot(x - 20.5, y - 50) / 15)
    b = swell(k)
    if not art:
        b *= max(0.0, min(1.0, max((y - 27) / 5, (x - 54) / 4, (9 - x) / 4)))
    s = (0.52 if art else 0.60) + 0.50 * a + 0.5 * e * e + 0.07 * b * (a + e)
    s = round(min(1.0, s) * 16) / 16
    lo, hi = (0.74, 0.60, 0.62), (1.04, 1.0, 0.95)
    r = rgb(c)
    return hexc([min(255, r[i] * (lo[i] + (hi[i] - lo[i]) * s)) for i in range(3)])


def compose(art):
    base = room(art)
    ns = {n.name: n for n in notes(art)}
    frames = []
    for k in range(FRAMES):
        f = dict(base)
        for i, n in enumerate(ns.values()):
            if n.name == 'slime':
                peeking(f, n, k)
            if n.name == 'cat' and PULL <= k < PINNED:
                empty(f, n)
                continue
            sheet(f, n, lift=(k + 9 * i) % 24 < 6)
            picture(f, n, k)
            pin(f, n)
        glow = dict(f)
        lantern(glow, art, k)
        own = {q for q in glow if glow[q] != f.get(q)}
        f = glow
        if k < SIT:                                      # it comes in behind the mug
            real_cat(f, k)
            still_life(f, k)
        else:
            still_life(f, k)
            real_cat(f, k)
        n = ns['cat']
        if PULL <= k < GONE or BACK <= k < PINNED:
            dy = at(HAND, k)[1] - 41
            sheet(f, n, dy=dy)
            picture(f, n, k, dy=dy)
        place_hand(f, k)
        f = {q: lit(c, *q, k, art, q in own) for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}
        frames.append(f)
    return frames


def empty(f, n):
    """Where the note hung: the wood behind it kept its colour, and the pin is still there."""
    for j in range(n.h):
        for i in range(n.w):
            q = n.spot(i, j)
            f[q] = mix(f[q], '#C07C4C', 0.35)
    pin(f, n)


def paint(v):
    """Print the frames: what never changes goes into the backdrop, the rest into one layer."""
    frames = compose(v.art)
    moving = [dict() for _ in frames]
    for p in frames[0]:
        cs = [f[p] for f in frames]
        v.back.put(*p, C(cs[0]))
        if len(set(cs)) > 1:
            assert v.art or not near_calm(*p), f'{p} changes beside the clock'
            for k, c in enumerate(cs):
                moving[k][p] = c
    v.anim('board', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = gk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT, background=BOARD[1])
    gk.finish(problems, code)
