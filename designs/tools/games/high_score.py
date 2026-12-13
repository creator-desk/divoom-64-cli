"""high-score: High Score, the winners' screen of an arcade game of our own (Games I, undated).

The picture. A tiny theatre on a game's screen: a dark violet stage whose horizon bends like a small
planet's, drawn in teal lines, and a podium of three chunky blocks. Three champions stand on it: a tall
blue one with a wobbly antenna (second), a round pink one with a single tooth (third), and on top a small
yellow one in big green shoes, under a golden cup larger than itself. The middle block carries the winner's
three initials on a board of split flaps, with a cursor that slides along under them.

The story, once a loop (48 frames at 200 ms):
- the cup leans, and the blue one puts up a hand and steadies it while the first firework blooms;
- the board turns its letters over to blanks, the cursor sliding back with them, and the yellow and the
  pink one change places with a hop. The third block is a lift: it carries the yellow one up until it can
  reach, and it hands the cup over as the new initials turn up;
- the pink one bites the cup to see if it is gold. It is. The tooth comes out, and is held up proudly;
- then it presses the tooth back in with a pop, the board turns over again, they hop back, and the pink
  one rides the lift to return the cup.

How it keeps calm: nothing blinks. Everything moves to a beat of three frames, two that may change and one
that holds, so no pixel goes there, back and there again within 0.6 s. Fireworks come one at a time, open
over six frames and sink over six, in muted sparks rather than a flash.

The art version carries HIGH SCORE and the score at the top, on flaps that turn with the board, and NEW
RECORD slides in under them. On the face the clock and date stand in the score's place."""
import math
import os
import string
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import games_kit as gk  # noqa: E402
from games_kit import C, N, mix, near_calm, stops_colour, text  # noqa: E402

SLUG = 'high-score'
FRAMES = 48
SPEED = 200
META = {"title": "High Score", "category": "creative",
        "description": "Three little champions on an arcade podium: the winner wobbles under a cup bigger than "
                       "itself, and the next one bites it to see if it is gold. "
                       "#highscore #arcade #pixelart"}

# ---- colours

SKY = [(0, '#0A0618'), (25, '#0D0820'), (36, '#1C0E3E'), (44, '#3A1A66'), (50, '#54227C')]
FLOOR = [(44, '#1C0E40'), (63, '#0E0726')]
TEAL = ['#174C62', '#1D7484', '#35C4C4']
BLOCK = {'top': '#D9C8FF', 'edge': '#A688F4', 'front': '#6C46D2', 'lit': '#8260E4', 'dark': '#4A2AA0', 'foot': '#341C78'}
CELL, CELL_HI, HINGE, BOARD = '#1A1034', '#30205A', '#0C061C', '#0C061C'
LETTER, CURSOR = '#FFF4D0', '#FFB42C'

PAL = {
    'o': '#7A1450', 'P': '#FFB0D4', 'p': '#FF66AC', 'd': '#D83C8C', 'c': '#E0489A', 'f': '#5C2090', 'F': '#9458D8', 'e': '#FFD4E4',           # pink
    'n': '#14286E', 'B': '#8CCCFF', 'b': '#3C94FF', 'D': '#2868DC', 'a': '#FF9A3C', 'A': '#FFD08C',           # blue
    'h': '#6C4A10', 'Y': '#FFFFC0', 'y': '#FFF046', 'g': '#E6C820',                                           # yellow
    'r': '#2CC452', 'R': '#A4F46C', 's': '#0E6C44', 'W': '#F4F0FF',                                           # its shoes
    'k': '#1C0A28', 'w': '#FFFFFF', 'm': '#5C0C34', 't': '#FF7890',
}
GOLD = {'o': '#7C400C', 'W': '#FFFCE0', 'Y': '#FFE97A', 'y': '#FFC524', 'g': '#E8861A', 'G': '#B8580E',
        'k': '#2C1250', 'K': '#8C5CC8', 'l': '#5C349C'}

# ---- when things happen (frames). Changes fall on the first and second frame of each beat of three.

LEAN = {0: 0, 3: -2, 4: -4, 6: -3, 7: 0}                     # the cup's tilt, px at its rim
STEADY = (6, 12)                                      # the blue one's hand on it
ROLLS = [('BUN', 6, 'YAY', 15), ('YAY', 33, 'BUN', 39)]   # letters turned off from, and the next on from
CROUCH = {0: 0, 9: 1, 12: 0, 33: 1, 36: 0}
# who stands where: (centre column, feet row); the third block's top is LIFT
LIFT = {0: 55, 15: 53, 16: 50, 21: 53, 22: 55, 39: 53, 40: 50, 45: 53, 46: 55}
TOP, SECOND = 50, 53
CX = (11, 31, 52)
YELLOW = {0: 'top', 12: (46, 50), 13: 'third', 36: (29, 43), 37: 'top'}
PINK = {0: 'third', 12: (29, 45), 13: 'top', 36: (46, 50), 37: 'third'}
# the cup: on somebody's head, between two of them, or at the pink one's mouth
CUP = {0: 'yellow', 18: (42, 28), 19: 'pink', 22: (44, 32), 24: 'bite', 27: (44, 32), 28: 'pink', 42: (42, 28), 43: 'yellow'}
TOOTH = {0: 'in', 27: 'flies', 28: 'held', 33: 'pressed', 34: 'pop', 36: 'in'}
RECORD = {0: None, 21: 52, 22: 35, 24: 20, 25: 12, 36: 2, 37: -14, 39: -32, 40: None}
SCORES = ('052300', '064800')
# a firework: first frame, centre on the face, centre and size in the art version, colours
FIREWORKS = [(3, (8, 34, 8), (8, 34, 8), ('#FFE9A0', '#FF9A4C', '#B04468')),
             (21, (55, 34, 8), (55, 34, 8), ('#C8FFF0', '#3CD8D0', '#2C6CA8')),
             (33, (5, 15, 5), (6, 33, 8), ('#FFD0F0', '#F070D0', '#8440B8'))]


def at(table, k):
    return table[max(f for f in table if f <= k)]


def rows(f, x0, y0, art, pal=PAL):
    for j, row in enumerate(art):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x0 + i, y0 + j)] = pal[ch]


def dots(f, points, c):
    for p in points:
        f[p] = c


# ---- the stage

def horizon(x):
    return 43.5 + 5.5 * ((x - 31.5) / 32) ** 2


def stage(art):
    f = {}
    for y in range(N):
        for x in range(N):
            h = horizon(x)
            if y < h:
                c = stops_colour(SKY, y + (43.5 - h) * 0.9)
            else:
                c = stops_colour(FLOOR, y)
            f[(x, y)] = c
    for d, t in ((0, 2), (4, 0), (9, 1), (15, 1)):              # rings round the little planet
        for x in range(N):
            f[(x, int(round(horizon(x) + d)))] = TEAL[t]
    for i in (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5):               # and the lines that run to its far side
        last = None
        for s in range(0, 400):
            y = 43.5 + s * 0.05
            q = (int(round(31.5 + i * (6.2 + (y - 43.5) * 0.55))), int(round(y)))
            if q != last and 3 < q[0] < 60 and q[1] > horizon(q[0]):
                f[q] = TEAL[0] if q[1] < horizon(q[0]) + 9 else mix(TEAL[0], TEAL[1], 0.5)
            last = q
    for x in range(N):
        f[(x, 63)] = '#0A0516'
    if art:                                                     # two beams from above, meeting on the cup
        for x0, way in ((-6, 1), (69, -1)):
            for y in range(43):
                for x in range(N):
                    off = abs(x - (x0 + way * y * 0.98))
                    if off < 3 + y * 0.12:
                        f[(x, y)] = mix(f[(x, y)], '#8C78FF', 0.11 if off < 2 + y * 0.06 else 0.06)
    for x, y, c in ((3, 5, 1), (60, 9, 0), (57, 21, 1), (8, 24, 0), (19, 33, 1), (45, 31, 0), (61, 38, 0), (2, 40, 0)):
        f[(x, y)] = ('#5A4A94', '#A89CE0')[c]
    return f


def block(f, x0, x1, top, digit=None):
    """A chunky block from row `top` to row 62: its upper face, and a front lit from the left."""
    for x in range(x0, x1 + 1):
        f[(x, top)] = BLOCK['top']
        f[(x, top + 1)] = BLOCK['edge']
        for y in range(top + 2, 63):
            f[(x, y)] = (BLOCK['foot'] if y == 62 else BLOCK['lit'] if x < x0 + 2 else
                         BLOCK['dark'] if x > x1 - 2 else BLOCK['front'])
    if digit:
        f.update({(x, y): c for (x, y), c in text(digit, (x0 + x1) // 2 - 1, top + 2 + (top < 54), BLOCK['top'],
                                                  shadow=BLOCK['foot']).items() if y < 62})


# ---- the board of initials

BIG = {'B': ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
       'U': ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
       'N': ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
       'Y': ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
       'A': [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"]}
OFF, ON = (0, 1, 3, 4), (0, 1, 3, 4)     # the steps at which a letter starts to turn, and the one before it lies flat


def flaps(k):
    """The board in frame k: for each cell, (the letter on its upper half, on its lower half); ' ' is a blank."""
    cells = list('BUN')
    halves = [(c, c) for c in cells]
    for old, off, new, on in ROLLS:
        for i in range(3):
            a, b = off + OFF[2 - i], off + OFF[3 - i]          # from the right, as the cursor rubs them out
            if k >= a:
                halves[i] = (' ', old[i]) if k < b else (' ', ' ')
            a, b = on + ON[i], on + ON[i + 1]
            if k >= a:
                halves[i] = (new[i], ' ') if k < b else (new[i], new[i])
    return halves


def cursor(k):
    """The left end of the cursor, sliding from the third cell to the first and back."""
    x = 2 * 7
    for _, off, _, on in ROLLS:
        for base, way in ((off, (14, 10, 7, 3, 0)), (on, (0, 3, 7, 10, 14))):
            for s, v in zip((0, 1, 3, 4, 6), way):
                if k >= base + s:
                    x = v
    return x


def flap(f, x, y, w, glyphs, up, low, colour):
    """One cell: a letter in two halves with the hinge between them; a half that has turned is blank."""
    h = len(next(iter(glyphs.values())))
    for half, ch in ((0, up), (1, low)):
        for j in range(h):
            if (j > h // 2) != bool(half):
                continue
            for i in range(w):
                on = ch != ' ' and glyphs[ch][j][i] == '#'
                if on:
                    f[(x + i, y + j)] = mix(colour, '#B08C9C', 0.35) if j == h // 2 else colour


def board(f, k):
    for x in range(21, 43):
        for y in range(52, 62):
            f[(x, y)] = BOARD
    halves = flaps(k)
    for i, (up, low) in enumerate(halves):
        x = 22 + 7 * i
        for a in range(6):
            for b in range(52, 61):
                f[(x + a, b)] = CELL_HI if b == 52 else HINGE if b == 56 and a in (0, 5) else CELL
        flap(f, x + (a > 9), 53, 5, BIG, up, low, LETTER)
    for a in range(6):
        f[(22 + cursor(k) + a, 61)] = CURSOR


# ---- the cup

TROPHY = ["...ooooooooooo...",
          "...oWWYYYYYYyo...",
          "YYYoyyyyyyyggoyyy",
          "Y..oYWYyyyyggo..g",
          "Y..oYWYyyyyggo..g",
          "Yy.oYWYyyyyggo.gg",
          ".yyoYWyyyyyggogg.",
          "....oYyyyyggo....",
          ".....oYyyggo.....",
          "......oYyGo......",
          ".....kKKlllk.....",
          "....kKllllllk...."]


def cup(f, cx, y, lean=0):
    """The cup upright with its rim at row y, its upper rows pushed `lean` px over."""
    for j, row in enumerate(TROPHY):
        rows(f, cx - 8 + int(round(lean * (11 - j) / 11)), y + j, [row], GOLD)


def cup_lying(f, x, cy):
    """The cup on its side, its rim toward the left at column x."""
    for j, row in enumerate(TROPHY):
        for i, ch in enumerate(row):
            if ch != '.':
                f[(x + j, cy - 8 + i)] = GOLD[ch]


# ---- the champions. Each is given the column of its middle and the row its feet stand on.

PINK_BODY = [".oo..oooo..oo.",
             "oPPooPPppoopdo",
             "oPcPPPPpppppdo",
             ".oPPPppppppdo.",
             "oPPppppppppppo",
             "oPpppppppppddo",
             "oPpppppppppddo",
             "oppppppppppddo",
             "oppppppppppddo",
             "oppppppppppddo",
             ".oppeeeeeeddo.",
             "..oodddddddo..",
             "..fFff..fFff.."]
BLUE_BODY = ["..nnnnnnn..",
             ".nBBBbbbbn.",
             "nBBbbbbbbDn",
             "nBbbbbbbbDn",
             "nBbbbbbbbDn",
             "nBbbbbbbbDn",
             "nBbbbbbbbDn",
             "nBbbbbbbbDn",
             "nBbbbbbbbDn",
             "nBbbbbbbDDn",
             "nbbbbbbDDDn",
             ".nDDDDDDDn.",
             ".nnn...nnn."]
YELLOW_BODY = ["...hhhhhhh...",
               "..hYYyyyygh..",
               ".hYYyyyyyygh.",
               ".hYyyyyyyygh.",
               ".hYyyyyyyygh.",
               ".hyyyyyyyggh.",
               ".hyyyyyyyggh.",
               ".hyyyyyygggh.",
               "..hhhhhhhhh..",
               ".sRrrs.sRrrs.",
               "sRrrrs.sRrrrs",
               "WWWWWW.WWWWWW"]


def eyes(f, x, y, gap, look, shut=False):
    """Two eyes, 2 x 3, `gap` px between them, their pupils left (-1) or right (1)."""
    for x0 in (x, x + 2 + gap):
        for i in (0, 1):
            for j in range(3):
                if shut:
                    if j == 1:
                        f[(x0 + i, y + j)] = PAL['k']
                else:
                    f[(x0 + i, y + j)] = PAL['k'] if j > 0 and i == (look > 0) else PAL['w']


def raised(f, x, y, way, near, far):
    """A thin arm from the shoulder (x, y) out and up over the head; way: -1 the left one, 1 the right."""
    for i, (a, b) in enumerate(((0, 0), (1, -1), (1, -2), (1, -3), (0, -4), (-1, -5))):
        f[(x + way * a, y + b)] = far if i > 3 else near


def arm(f, points, body, edge):
    for (x, y) in points:
        for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if q not in points:
                f[q] = edge
    dots(f, points, body)


def squash(body, n):
    """The body a row shorter for each step of the crouch, taken from under its face."""
    return body[:7] + body[7 + n:] if n else body


def pink(f, cx, feet, k, carrying):
    n = at(CROUCH, k)
    body = squash(PINK_BODY, n)
    x, y = cx - 6, feet - len(body) + 1
    tooth = at(TOOTH, k)
    cp = at(CUP, k)
    up = carrying or cp == (42, 28)
    if up:                                                      # its hands on the cup
        raised(f, x + 14, y + 5, 1, PAL['p'], PAL['P'])
        if tooth not in ('held', 'pressed', 'pop'):
            raised(f, x - 1, y + 5, -1, PAL['P'], PAL['P'])
    elif cp not in ('bite', (44, 32)) or feet > TOP:
        arm(f, [(x - 1, y + 8), (x - 1, y + 9)], PAL['p'], PAL['o'])
        arm(f, [(x + 14, y + 8), (x + 14, y + 9)], PAL['d'], PAL['o'])
    rows(f, x, y, body)
    biting = cp == 'bite'
    dx = 1 if biting else 1 if cp == (44, 32) else 0
    look = 1 if cp in ('bite', (44, 32)) or carrying and feet > TOP else -1
    if tooth in ('held', 'pressed'):
        look = -1
    eyes(f, x + 4 + dx, y + 3, 2, look, shut=tooth == 'flies' or tooth == 'pop')
    mx, my = x + 4 + dx, y + 7
    if biting:
        dots(f, [(mx + a, my + b) for a in range(3, 9) for b in (-1, 0, 1)], PAL['m'])
    elif tooth == 'flies':                                      # ow
        dots(f, [(mx + a, my + b) for a in range(1, 5) for b in range(3)], PAL['m'])
    elif tooth == 'pressed':
        dots(f, [(mx + a, my + b) for a in range(1, 5) for b in range(3)], PAL['m'])
        dots(f, [(mx + a, my + b) for a in (2, 3) for b in (1, 2)], PAL['w'])
    else:                                                       # a wide smile, with the tooth or the gap where it was
        dots(f, [(mx + a, my) for a in range(6)] + [(mx + a, my + 1) for a in range(1, 5)], PAL['m'])
        if tooth == 'held':
            dots(f, [(mx + 2, my + 2), (mx + 3, my + 2)], PAL['m'])
            dots(f, [(mx + 2, my + 1), (mx + 3, my + 1)], PAL['t'])
        else:
            dots(f, [(mx + 2, my), (mx + 3, my), (mx + 2, my + 1), (mx + 3, my + 1)], PAL['w'])
            f[(mx + 2, my + 2)] = f[(mx + 3, my + 2)] = PAL['w'] if n == 0 else PAL['m']
    if tooth == 'held':                                         # the arm out, and the tooth on high
        arm(f, [(x, y + 7), (x - 1, y + 6), (x - 2, y + 5), (x - 3, y + 4)], PAL['p'], PAL['o'])
        molar(f, x - 5, y)
    elif tooth == 'pressed':
        arm(f, [(x, y + 9), (x + 1, y + 10), (x + 2, y + 10), (x + 3, y + 10), (x + 4, y + 10), (x + 5, y + 10)], PAL['P'], PAL['o'])
    elif tooth == 'pop':
        arm(f, [(x - 1, y + 8), (x - 1, y + 9)], PAL['p'], PAL['o'])


def molar(f, x, y):
    """The tooth, as large as it feels: 4 x 4 with two roots."""
    dots(f, [(x + a, y + b) for a in range(4) for b in range(3)] + [(x, y + 3), (x + 3, y + 3)], PAL['w'])
    dots(f, [(x + 3, y + 1), (x + 3, y + 2), (x + 3, y + 3)], '#C8C4F0')


def blue(f, k):
    x, y = CX[0] - 5, SECOND - len(BLUE_BODY) + 1
    sway = (0, 1, 1, 0, -1, -1)[(k // 3) % 6] if k < 45 else 0
    dots(f, [(x + 5, y - 1), (x + 5 + (sway > 0) - (sway < 0), y - 2)], PAL['b'])
    bx, by = x + 5 + 2 * sway - (sway < 0), y - 4
    dots(f, [(bx, by), (bx + 1, by), (bx, by + 1), (bx + 1, by + 1)], PAL['a'])
    f[(bx, by)] = PAL['A']
    steady = STEADY[0] <= k < STEADY[1]
    cheer = 28 <= k < 33
    if steady:
        reach = [(11, 4), (12, 3), (12, 2), (13, 1), (13, 0), (14, -1), (14, -2), (15, -3), (15, -4), (16, -5)]
        arm(f, [(x + a, y + b) for a, b in reach], PAL['b'], PAL['n'])
        dots(f, [(x + a, y + b) for a in (17, 18) for b in (-5, -6)], PAL['B'])
    elif cheer:
        arm(f, [(x - 1, y + 6), (x - 2, y + 5), (x - 2, y + 4)], PAL['B'], PAL['n'])
    if not steady:
        arm(f, [(x + 11, y + 7), (x + 11, y + 8)], PAL['D'], PAL['n'])
    if not cheer:
        arm(f, [(x - 1, y + 7), (x - 1, y + 8)], PAL['B'], PAL['n'])
    rows(f, x, y, BLUE_BODY)
    eyes(f, x + 3, y + 3, 1, 1)
    if steady or cheer or 24 <= k < 28:                          # an O
        dots(f, [(x + a, y + b) for a in (4, 5, 6) for b in (7, 8)], PAL['n'])
    else:
        dots(f, [(x + 3, y + 7), (x + 7, y + 7), (x + 4, y + 8), (x + 5, y + 8), (x + 6, y + 8)], PAL['n'])


def yellow(f, cx, feet, k, carrying):
    n = at(CROUCH, k)
    body = squash(YELLOW_BODY, n)
    x, y = cx - 6, feet - len(body) + 1
    lean = at(LEAN, k) if carrying else 0
    up = carrying or at(CUP, k) == (42, 28)
    if up:
        raised(f, x, y + 5, -1, PAL['y'], PAL['Y'])
        raised(f, x + 12, y + 5, 1, PAL['g'], PAL['y'])
    else:
        arm(f, [(x, y + 6), (x, y + 7)], PAL['Y'], PAL['h'])
        arm(f, [(x + 12, y + 6), (x + 12, y + 7)], PAL['g'], PAL['h'])
    if not carrying:                                            # two hairs, flat under the cup
        dots(f, [(x + 6, y - 1), (x + 5, y - 2), (x + 7, y - 1), (x + 8, y - 2)], PAL['g'])
    rows(f, x, y, body)
    eyes(f, x + 4, y + 3, 1, -1 if lean or feet > TOP or cx > 40 else 1, shut=False)
    if lean:
        dots(f, [(x + 5, y + 7), (x + 6, y + 6), (x + 7, y + 7)], PAL['k'])
    else:
        dots(f, [(x + 4, y + 6), (x + 8, y + 6), (x + 5, y + 7), (x + 6, y + 7), (x + 7, y + 7)], PAL['k'])


# ---- fireworks

def firework(f, cx, cy, size, age, colours, free):
    """Sparks on nine rays: they open over six frames, then sink and go out over six more."""
    if not 0 <= age < 12:
        return
    step = (age // 3) * 2 + min(age % 3, 1)                     # 0 .. 7, on the beat
    grow = (0.28, 0.55, 0.8, 0.95, 1.0, 1.04, 1.07, 1.1)[step]
    fall = (0, 0, 0, 0, 1, 2, 3, 4)[step]
    fade = (0.35, 0.1, 0, 0, 0.15, 0.38, 0.6, 0.78)[step]
    hot, mid, low = colours
    for y in range(int(cy - size), int(cy + size) + 1):         # the glow it throws on the dark
        for x in range(int(cx - size), int(cx + size) + 1):
            d = math.hypot(x - cx, y - cy) / (size * grow)
            if d < 0.95 and (x, y) in f and free(x, y):
                f[(x, y)] = mix(f[(x, y)], low, round(6 * 0.5 * (1 - d * d)) / 6 * (1 - fade))
    for i in range(9):
        a = 2 * math.pi * (i + 0.2) / 9
        long = 1.0 if i % 2 else 0.78
        inner = (0.0, 0.1, 0.3, 0.42, 0.5, 0.62, 0.78, 0.92)[step] * size * long
        outer = size * grow * long
        drop = lambda r: fall * (r / size) ** 2
        for s in range(int(outer * 2) + 1):
            r = s / 2
            if r < inner:
                continue
            q = (int(round(cx + r * math.cos(a))), int(round(cy + r * math.sin(a) + drop(r))))
            if q in f and free(*q):
                c = hot if r > outer - 1.2 else mid if r > (inner + outer) / 2 - 0.3 else low
                f[q] = mix(c, f[q], fade)


# ---- the score, in the art version

DIGIT = {d: [''.join(ch * 2 for ch in row) for row in gk.FONT[d] for _ in (0, 1)] for d in string.digits}


def score(f, k):
    """HIGH SCORE, and six digits on flaps that turn over with the board's letters."""
    f.update(text('HIGH SCORE', 32, 2, gk.TEXT[1], centre=True))
    for i in range(6):
        pair = 0 if i in (4, 5) else 1 if i == 3 else 2
        up = low = SCORES[0][i]
        for (_, _, _, on), new in zip(ROLLS, SCORES[::-1]):
            if k >= on + ON[2 - pair]:
                up = new[i]
            if k >= on + ON[3 - pair]:
                low = new[i]
        x = 9 + 8 * i
        for half, ch in ((range(5), up), (range(5, 10), low)):
            for j in half:
                for a in range(6):
                    if DIGIT[ch][j][a] == '#':
                        f[(x + a, 9 + j)] = ('#FFF8D8', '#FFF0B0', '#FFE688', '#FFDC60', '#FFD040',
                                             '#FFC034', '#FFB02C', '#FFA028', '#FF9028', '#F8802C')[j]


def record(f, k):
    x = at(RECORD, k)
    if x is not None:
        f.update({p: c for p, c in text('NEW RECORD', x, 21, '#FF8CD0').items() if 0 <= p[0] < N})


# ---- together

def spot(where, k, i=2):
    return {'top': (CX[1], TOP), 'third': (CX[2], at(LIFT, k))}.get(where, where)


def compose(art):
    base = stage(art)
    free = (lambda x, y: True) if art else (lambda x, y: not near_calm(x, y))
    frames = []
    for k in range(FRAMES):
        f = dict(base)
        for start, face_at, art_at, colours in FIREWORKS:
            firework(f, *(art_at if art else face_at), k - start, colours, free)
        if art:
            score(f, k)
            record(f, k)
        block(f, 2, 20, SECOND, '2')
        block(f, 43, 61, at(LIFT, k), '3')
        block(f, 21, 42, TOP)
        board(f, k)
        blue(f, k)
        c = at(CUP, k)
        y_at, p_at = spot(at(YELLOW, k), k), spot(at(PINK, k), k)
        yellow(f, *y_at, k, c == 'yellow')
        pink(f, *p_at, k, c == 'pink')
        n = at(CROUCH, k)
        if c == 'yellow':
            cup(f, y_at[0], y_at[1] - 22 + n, at(LEAN, k))
        elif c == 'pink':
            cup(f, p_at[0], p_at[1] - 22 + n)
        elif c == 'bite':
            cup_lying(f, 37, 45)
        else:
            cup(f, *c)
        if at(TOOTH, k) == 'flies':
            molar(f, 20, 33)
        frames.append({q: v for q, v in f.items() if 0 <= q[0] < N and 0 <= q[1] < N})
    return frames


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
    v.anim('podium', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = gk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, background=SKY[0][1])
    gk.finish(problems, code)
