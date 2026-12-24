"""stakeout: Stakeout, two detectives in an old car across from an all-night diner (Film I, undated).

The picture. We sit on the back seat and look out between two heads, through the windscreen and over a wet
street, at a long chrome-edged diner full of warm yellow light: red stools, a cook in a tall cap and one
guest in a big collar. Pink and turquoise neon lies in ribbons on the road. Inside the car it is dark and
lived-in: a soft green dial, a steaming paper cup, a half-eaten pink doughnut on a napkin, a pair of
binoculars and a round little bird that nods. The large detective sleeps under a crumpled hat, and the small
one, with a bun and big glasses, is wide awake and bored.

The story, once a loop (48 frames at 200 ms):
- a few drops run down the glass and the wiper passes once. She yawns, lifts the binoculars and watches the
  cook slide a slice of pie along the counter;
- the guest gets up, comes to the window, lifts a pair of binoculars, and looks straight back at her. She
  lowers hers, and so does he. She ducks, and he waves with his fork;
- she elbows her partner, who wakes with a start and salutes the steering wheel. By the time he looks, the
  guest sits with his back to them, eating. He shrugs, eats her doughnut and goes back to sleep;
- she sighs, opens a paper bag, takes a bite of the next doughnut and puts it on the napkin.

How it keeps calm: the sign glows steadily, and only the steam of its neon cup dims a little and returns over
twelve frames. People hold a pose two frames or more, apart from the half-way step of her duck, the wiper and the road's ribbons step on even
frames in tones close to what is behind them, and a drop lights a pixel once.

The face has the night sky alone behind the clock, with the diner low under it. The art version shows the
windscreen up to the roof, with a larger diner and a mirror that holds two pairs of tired eyes."""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film_kit as fk  # noqa: E402
from film_kit import C, N, mix, rgb  # noqa: E402

SLUG = 'stakeout'
FRAMES = 48
SPEED = 200
META = {"title": "Stakeout", "category": "creative",
        "description": "Two sleepy detectives watch an all-night diner through a rainy windscreen, until the "
                       "guest looks back. #detective #diner #pixelart"}

# ---- colours

INK = '#140B1C'
PAL = {
    'k': INK, 'w': '#FFFFFF', 'x': '#FFF0D0',
    'g': '#5E7A52', 'G': '#8CAA68', 'd': '#3A5244', 'y': '#FFD27A', 'o': '#E0702C', 'O': '#A84424',          # his hat
    'f': '#E09A70', 'F': '#FFC898', 's': '#B06850', 'q': '#86483E', 'b': '#6A3A28', 'B': '#96583A',          # his face
    'r': '#C03848', 'R': '#F06A64', 'c': '#7A4A34', 'C': '#A86C44', 'v': '#50302C',                         # scarf and coat
    'h': '#2A2450', 'H': '#5C58A0', 'j': '#1C1638', 'e': '#B86C48', 'E': '#E49A68', 'u': '#8A4A3C',          # she
    'l': '#CDEBFF', 'L': '#8FC4F0', 'm': '#8C2430', 'p': '#F07C78', 't': '#1F8C94', 'T': '#48C8BC', 'z': '#155E70',
    'a': '#E8642C', 'A': '#FFA050', 'n': '#3A4A9C', 'M': '#6C84DC', 'D': '#2A306C',                         # the guest
    'W': '#FFFFFF', 'i': '#D8D4EC', 'I': '#A49CC8',                                                          # the cook
    'Z': '#B4E4FF', 'J': '#4A88C8',                                                                          # lenses
    'P': '#FF7CB8', 'Q': '#FFB8DC', 'K': '#D08038', 'N': '#F0B060', 'S': '#8E5024',                          # doughnut, bag
    'U': '#F4F0E8', 'V': '#D4D8F4', 'X': '#78709C', 'Y': '#E84C50',
}

# ---- when things happen (frames)

WIPE = (2, (24, 52, 80, 104, 66, 36))                 # the wiper: first frame, then its angles, two frames each
# the small detective: how her face is, and what she does
HER = {0: 'bored', 3: 'yawn', 7: 'watch', 23: 'lower', 26: 'duck', 30: 'elbow', 34: 'point', 38: 'sigh',
       41: 'bag', 43: 'hold', 45: 'bite', 47: 'bored'}
# the large one
HIM = {0: 'sleep', 31: 'start', 33: 'salute', 36: 'look', 38: 'shrug', 40: 'take', 42: 'eat', 45: 'sleep'}
LEAN = {0: 0, 23: 1, 26: 2, 27: 3, 29: 4, 30: 5, 32: 4, 39: 3, 41: 2, 43: 1, 47: 0}       # how far she comes over to him
COOK = {0: 'wipe', 8: 'slide', 11: 'rest'}
GUEST = {0: 'sit', 14: 'up', 16: 'walk', 18: 'near', 20: 'watch', 24: 'lower', 26: 'wave0', 27: 'wave1', 29: 'wave0',
         32: 'walk', 34: 'sit', 36: 'fork', 39: 'sit', 42: 'fork', 45: 'sit'}
SLIDE = {8: 45, 10: 43, 11: 42, 12: 40, 13: 39, 14: 38}           # the plate on the counter: its left end


def at(table, k):
    return table[max(f for f in table if f <= k)]


def rows(f, x0, y0, art, swap=None, flip=False):
    w = max(len(r) for r in art)
    for j, row in enumerate(art):
        for i, ch in enumerate(row):
            if ch not in '. ':
                f[(x0 + (w - 1 - i if flip else i), y0 + j)] = PAL[(swap or {}).get(ch, ch)]


def outline(px, colour=INK):
    edge = {(x + a, y + b) for x, y in px for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))}
    return {**{q: colour for q in edge}, **px}


def segment(ax, ay, bx, by):
    m = max(abs(bx - ax), abs(by - ay), 1)
    return [(round(ax + (bx - ax) * i / m), round(ay + (by - ay) * i / m)) for i in range(m + 1)]


HIS_BONE, HER_BONE = 11, 10.2                         # half an arm, shoulder to elbow and elbow to hand, the same in every pose


def elbow(a, b, bone):
    """The elbow between shoulder a and hand b: it hangs below the way from one to the other, and out in front of a
    raised hand. The build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = math.hypot(dx, dy)
    assert far <= 2 * bone, ('out of reach', a, b, round(far, 1))
    out = math.sqrt(bone ** 2 - far ** 2 / 4) / far * (1 if dx > 0 else -1)
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def arm(f, a, b, bone, tones, hand, over=None):
    """A sleeve three pixels thick from the shoulder a over its elbow to the hand b, its upper side lit; the hand is
    four pixels wide. What it holds (`over`) goes between the sleeve and the hand."""
    m = elbow(a, b, bone)
    way = [q for u, v in ((a, m), (m, b)) for q in segment(*(math.floor(c + 0.5) for c in (*u, *v)))]
    sleeve = {(x + i, y + j) for x, y in way for i, j in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))}
    px = outline({(x, y): tones[0 if (x, y - 1) not in sleeve or (x - 1, y) not in sleeve else
                                    2 if (x, y + 1) not in sleeve or (x + 1, y) not in sleeve else 1] for x, y in sleeve})
    # no dark edge at the shoulder, where the sleeve grows out of the coat
    f.update({q: c for q, c in px.items() if q in sleeve or math.dist(q, a) > 6 or f.get(q) not in tones})
    if over:
        over()
    x, y = (math.floor(c + 0.5) for c in b)
    f.update(outline({(x + i, y + j): hand[max(0, j)] if j < 2 else hand[2] for i in range(-2, 2) for j in range(-1, 2)
                      if (i, j) not in ((-2, -1), (1, 1))}))


# ---- where everything is

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.roof, self.win, self.sill, self.kerb, self.road = 13, 17, 32, 36, 37
            self.car = 2                                          # how far the car's own rows are moved down
            self.sign = (46, 3)
        else:
            self.roof, self.win, self.sill, self.kerb, self.road = 28, 31, 41, 43, 44
            self.car = 5
            self.sign = (54, 18)
        self.dash = 44 + self.car
        self.counter = self.win + (9 if art else 6)


# ---- outside

SKY = [(0, '#0B0A20'), (14, '#0F0D28'), (26, '#151030'), (34, '#2A1846'), (44, '#3C1E50')]
SKY_ART = [(0, '#0B0A22'), (6, '#141032'), (13, '#2C1A4C'), (20, '#4A2458')]
GOLD = ['#FFE79A', '#FFD772', '#FFC552', '#F4A83C']
PINK = '#FF5CA8'
TEAL = '#3CE4D8'


def hum(k):
    """How bright the neon steam is: it dims a little and returns, once a loop, over twelve frames."""
    u = (k - 12) / 12
    return 1 - 0.42 * (0.5 - 0.5 * math.cos(2 * math.pi * u)) if 0 <= u <= 1 else 1.0


def street(p):
    """The sky, the dark houses behind and the diner, as they always are."""
    f = {}
    stops = SKY_ART if p.art else SKY
    for y in range(N):
        for x in range(N):
            f[(x, y)] = fk.stops_colour(stops, y)
    houses = ((0, 7, 5), (7, 13, 9), (13, 21, 6), (56, 64, 8)) if p.art else ((0, 9, 7), (55, 64, 1))
    for a, b, h in houses:
        for x in range(a, b):
            for y in range(p.roof - h, p.kerb):
                f[(x, y)] = '#1B1238' if y > p.roof - h else '#3C2A60'
    for x, y in (((2, 10), (9, 7), (9, 11), (16, 10)) if p.art else ((3, 23), (6, 26))):
        f[(x, y)] = f[(x + 1, y)] = '#C8703C'
    a, b = 3, 60
    r, w, s = p.roof, p.win, p.sill
    for x in range(a, b + 1):
        for y in range(r, p.kerb):
            e = min(x - a, b - x)
            if e == 0 and y in (r, r + 1) or e == 1 and y == r:
                continue
            if y < w:
                t = ['#F2F4FF', PINK, '#6A5C94', TEAL] if p.art else ['#E4E8FF', PINK, '#5A4C88']
                c = t[y - r]
            elif y < s:
                v = (y - w) / (s - w)
                c = GOLD[0] if v < 0.3 else GOLD[1] if v < 0.62 else GOLD[2]
            else:
                c = ['#F2F4FF', '#2C9CA4', '#E84C50', '#1C5C78'][y - s] if p.art else ['#E4E8FF', '#2C9CA4'][y - s]
            f[(x, y)] = c
    for y in range(w, s):                                         # what stands along the back wall
        for x in range(a + 1, b):
            if y == w:
                f[(x, y)] = '#F0A03C'
    shelf = w + (5 if p.art else 3)
    for x in range(a + 2, b - 1):
        if not 24 <= x <= 33:
            f[(x, shelf)] = '#C87838'
            if x % 4 in (0, 1) and x < 58:
                f[(x, shelf - 1)] = ('#FFFFFF', '#F07060', '#48B8B0')[x // 4 % 3]
                if p.art:
                    f[(x, shelf - 2)] = ('#FFFFFF', '#F07060', '#48B8B0')[x // 4 % 3]
    ct = p.counter
    for x in range(a, b + 1):
        f[(x, ct)] = '#FFFFFF' if x % 7 else '#FFE79A'
        for y in range(ct + 1, s):
            f[(x, y)] = '#2FA09C' if y == ct + 1 else '#1E7C88'
    for cx in (8, 15, 28, 36, 49, 55) if p.art else (8, 15, 29, 37, 47, 55):
        stool(f, p, cx)
    for x in (a, 19, 45, b):                                      # the window posts, with nothing across them
        for y in range(w, s):
            f[(x, y)] = '#8C7CB0' if y > w else '#5A4C88'
    for x in range(0, N):
        f[(x, p.kerb)] = '#B8824E' if a <= x <= b else '#4C3458'
    return f


def stool(f, p, cx):
    y = p.counter + (2 if p.art else 1)
    for i in range(-2, 3):
        f[(cx + i, y)] = '#FF6A60' if i < 1 else '#E84048'
        if p.art:
            f[(cx + i, y + 1)] = '#B02840'
    for j in range(y + (2 if p.art else 1), p.sill):
        f[(cx, j)] = '#D8DCF4'


# the sign: a cup in pink tubes with a curl of turquoise steam, no words
CUP = ["xxxxxxxx..",
       "x......xxx",
       "x......x.x",
       "x......xxx",
       ".x....x...",
       "..xxxx...."]
CUP_FACE = ["xxxxxxx.", "x.....xx", "x.....xx", ".x...x..", "..xxx..."]
STEAM = ["....x.", ".x.x..", "x..x..", ".x..x."]


def sign(own, p, k):
    x0, y0 = p.sign
    lv = hum(k // 2 * 2)
    tubes = {}
    for j, row in enumerate(CUP if p.art else CUP_FACE):
        for i, ch in enumerate(row):
            if ch == 'x':
                tubes[(x0 + i, y0 + 4 + j)] = '#FF8CC4' if j == 0 else PINK
    for j, row in enumerate(STEAM):
        for i, ch in enumerate(row):
            if ch == 'x':
                tubes[(x0 + 1 + i, y0 + j)] = mix('#1E5070', '#6CFFF0', lv)
    return tubes


def halo(f, p):
    """The sign's still glow on the sky round it."""
    x0, y0 = p.sign
    for (x, y), c in list(f.items()):
        if y < p.roof:
            d = math.hypot(x - x0 - 4.5, (y - y0 - 5) * 1.1)
            if d < (12 if p.art else 10):
                f[(x, y)] = mix(c, '#A02C84', 0.5 * (1 - d / (12 if p.art else 10)) ** 1.2)


RIBBONS = ((6, 2.2, TEAL, .7), (13, 1.8, PINK, .8), (23, 2.2, PINK, 1.0), (31, 2.6, '#FFC552', 1.0), (39, 2.2, TEAL, .95),
           (46, 1.6, '#FFC552', .8), (52, 3.0, PINK, 1.0), (60, 1.8, TEAL, .6))


def road(p, k):
    """The wet street: each lamp's colour hangs in a ribbon below it, and its rows shift by a pixel now and then."""
    f = {}
    t = k // 4
    deep = p.dash - p.road
    for y in range(p.road, p.dash + 1):
        v = (y - p.road) / max(1, deep)
        shift = (0, 1, 0, -1)[(t + y * 3) % 4] * (0.6 if y % 2 else 0.35)
        for x in range(N):
            c = mix('#2E1C4C', '#171234', min(1, v * 1.3))
            for cx, w, tone, amount in RIBBONS:
                d = abs(x - cx - shift) / (w * (1 + 0.35 * v))
                if d < 1.5:
                    a = amount * (1 - v * 0.55) * max(0.0, 1 - d / 1.5) ** 0.7
                    a *= 1.0 if (y + int(cx)) % 3 else 0.62
                    c = mix(c, tone, 0.88 * a)
            f[(x, y)] = c
    return f


# ---- the people in the diner

COOK_ART = [".WWWWW.",
            "WWWWWWi",
            ".WWWWi.",
            ".Ffffs.",
            ".FkfkB.",
            ".bbbbb.",
            ".sfffs.",
            "WWYYWWi",
            "WWWYWWi"]
COOK_FACE = [".WWWW.", "WWWWWi", ".FfFb.", ".fbbb.", "WWYWWi", "WWWYWi"]
SIT_ART = ["...kkkkkkk...",
           "..kaAAAaaak..",
           "..kaAAaaaak..",
           ".kFaAaaaaask.",
           ".kFaaaaaaask.",
           "kkkkaaaaakkkk",
           "kMMkkfffkkMnk",
           "kMnMkkkkkMnDk",
           "kMnnnnDnnnnDk",
           "kMnnnnDnnnnDk",
           ".kkkkkkkkkkk."]
SIT_FACE = ["...kkkkk...",
            "..kaAAaak..",
            "..kaAaaak..",
            ".kFaaaaask.",
            ".kkaaaaakk.",
            "kMMkkakkMnk",
            "kMnnkkknnDk",
            "kMnnnDnnnDk",
            "kMnnnDnnnDk",
            ".kkkkkkkkk."]
WATCH_ART = ["....kkkkk....",
             "..kkaAAaakk..",
             ".kaAAaaaaaak.",
             ".kaaffffaaak.",
             "kkkkkfffkkkkk",
             "kZZJkkkkkZZJk",
             "kZJJkXXXkZJJk",
             "kJJJkkkkkJJJk",
             "kFkkkfFfkkkFk",
             "kffkfmmmfkffk",
             "kMMMkkkkkMMMk",
             "kMnnMkkkMnnDk",
             "kMnnnMnMnnnDk",
             "kMnnnnMnnnnDk",
             "kMnnnnMnnnnDk"]
PLAIN_ART = ["....kkkkk....",
             "..kkaAAaakk..",
             ".kaAAaaaaaak.",
             ".kaaffffaaak.",
             ".kafffffffak.",
             ".kffkfffkffk.",
             ".kffkfffkffk.",
             ".kpffFFfffpk.",
             "kkkffmmmffkkk",
             "kMkkfffffkkMk",
             "kMMMkkkkkMMMk",
             "kMnnMkkkMnnDk",
             "kMnnnMnMnnnDk",
             "kMnnnnMnnnnDk",
             "kMnnnnMnnnnDk"]
WATCH_FACE = ["..kkkkkkk..",
              ".kaaAAaaak.",
              "kkkkkakkkkk",
              "kZZJkkkZZJk",
              "kZJJkXkZJJk",
              "kkkkkfkkkkk",
              "kfkfmmmfkfk",
              "kMMkkkkkMMk",
              "kMnnMkMnnDk",
              "kMnnnMnnnDk"]
PLAIN_FACE = ["..kkkkkkk..",
              ".kaaAAaaak.",
              ".kaaaaaaak.",
              ".kaffffFak.",
              ".kfkfffkfk.",
              ".kffmmmffk.",
              "kMkkfffkkMk",
              "kMMMkkkMMDk",
              "kMnnMkMnnDk",
              "kMnnnMnnnDk"]
FORK = ["V.V.V",
        "V.V.V",
        "VVVVV",
        ".VVV.",
        "..V..",
        "..V.."]


def inside(own, p, k):
    """The cook, the slice of pie and the guest, seen through the middle pane."""
    ct, art = p.counter, p.art
    cx = 50
    pose = at(COOK, k)
    cook = {}
    rows(cook, cx, ct - (9 if art else 6), COOK_ART if art else COOK_FACE)
    if pose == 'slide':
        for i in range(1, 4):
            cook[(cx - i, ct - 2)] = PAL['W' if i < 3 else 'F']
    if pose == 'slide' and k < 11:
        for i in range(3):
            cook[(cx - 1 - i, ct - 2)] = PAL['W']
        cook[(cx - 4, ct - 2)] = PAL['F']
    cook = outline(cook, '#B0702C')
    own.update({q: c for q, c in cook.items() if p.win <= q[1] < ct})
    if 8 <= k:                                                    # the slice goes to the guest, and waits there
        x = at(SLIDE, k)
        if k < 47:
            px = {(x + i, ct - 1): PAL['W'] for i in range(5)}
            for i in range(1, 5):
                if k < 38 or k < 42 and i > 1 or k < 45 and i > 2:
                    px[(x + i, ct - 2)] = PAL['Y' if i < 4 else 'S']
                    if i > 1:
                        px[(x + i, ct - 3)] = PAL['K' if i < 4 else 'S']
            own.update(px)
    g = at(GUEST, k)
    gx = 24 if art else 27
    if g in ('sit', 'fork'):
        s = SIT_ART if art else SIT_FACE
        rows(own, gx, p.counter - (7 if art else 6), s)
        if g == 'fork':                                           # an elbow goes out as he eats
            w = gx + len(s[0])
            e = {(w - 1, ct): PAL['M'], (w, ct + 1): PAL['M'], (w - 1, ct + 1): PAL['n'], (w - 1, ct + 2): PAL['D'], (w, ct + 2): PAL['D']}
            own.update(outline(e))
        return
    big = {'watch': WATCH_ART if art else WATCH_FACE}.get(g, PLAIN_ART if art else PLAIN_FACE)
    dy = {'up': 2, 'walk': 1}.get(g, 0)
    x = {'up': 25, 'walk': 26, 'near': 27}.get(g, 28) + (0 if art else 1)
    px = {}
    rows(px, x, p.sill - len(big) + dy, big, None if g.startswith('wave') else {'m': 's'})
    if g.startswith('wave'):
        hx, hy = x - (1 if art else 0) - (g == 'wave1'), p.sill - (9 if art else 6)
        hand = {(hx, hy): PAL['F'], (hx + 1, hy): PAL['f'], (hx, hy + 1): PAL['f'], (hx + 1, hy + 1): PAL['f']}
        for j in range(2, 5):
            hand[(hx, hy + j)], hand[(hx + 1, hy + j)] = PAL['M'], PAL['n']
        for i in range(hx + 2, x + 2):                            # his elbow, back to the shoulder
            hand[(i, hy + 4)] = PAL['n']
        fork = {}
        rows(fork, hx - 2, hy - (6 if art else 4), FORK if art else [FORK[0], FORK[1], FORK[3], FORK[4]])
        px.update(outline({**fork, **hand}))
    own.update({q: c for q, c in px.items() if q[1] < p.sill and 19 < q[0] < 45})


# ---- the glass

DROPS = ((5, 6, 3, 14), (12, 22, 8, 12), (57, 30, 4, 12), (43, 18, 33, 12), (22, 8, 38, 14), (50, 31, 20, 10), (61, 4, 27, 16),
         (9, 3, 40, 16), (41, 14, 24, 12), (49, 12, 14, 12), (28, 34, 44, 12))
BEADS = ((8, 14), (15, 5), (19, 11), (44, 12), (59, 16), (4, 27), (21, 40), (45, 38), (57, 25), (41, 41), (24, 42))


def drops(own, p, k):
    """Drops run down the glass, a row a frame; beads hang still."""
    for x, y in BEADS:
        if y < p.dash and (p.art or y > 28 or x < 10):
            own[(x, y)] = ('bead', 0.34)
    for x0, y0, start, long in DROPS:
        n = (k - start) % FRAMES
        if n < long + 4:
            for t in range(4):
                s = n - t
                if 0 <= s < long:
                    x, y = x0 + (s > long * 0.6), y0 + s
                    if y < p.dash and (p.art or y > 28 or not 9 < x < 55):
                        own[(x, y)] = ('bead', (0.75, 0.5, 0.32, 0.18)[t])


def wiper(p, k):
    """The wiper's arm as the pixels it dims, held two frames at each angle."""
    start, angles = WIPE
    i = (k - start) // 2
    a = math.radians(angles[i]) if 0 <= i < len(angles) else math.radians(3)
    cx, cy, long = 20, p.dash - 1, 30 if p.art else 18
    px = {}
    for s in range(long * 2):
        x, y = cx + math.cos(a) * s / 2, cy - math.sin(a) * s / 2
        px[(round(x), round(y))] = 0.5
    return px


# ---- the car

CUPS = ["kkkkkkk", "kUUUUVk", "kKKKKSk", "kNKKKSk", "kNKKKSk", ".kUUVk.", ".kkkkk."]
NUT = ["..kkkk...",
       ".kPQPPk..",
       "kPQPPPxk.",
       "kPPkkPPxk",
       "kPPkkPQPk",
       "kNPPPPPNk",
       ".kNNNNNk."]
WHOLE = ["..kkkkk..",
         ".kPQPPPk.",
         "kPQPPPPPk",
         "kPPkkkPPk",
         "kPPkkkQPk",
         "kNPPPPPNk",
         ".kNNNNNk."]
NAPKIN = [".UUUUUUUU.", "UUUUUUUUUV"]
BIRD = [".kkkk..",
        "kJJJJk.",
        "kJkJJok",
        ".kJJk..",
        "kJZJJk.",
        "kJxxJk.",
        ".kkkk.."]
GLASSES = [".kkk.kkk.", "kXhkkkXhk", "kXhhXhXhk", "khhkkkhhk", "kZJk.kZJk", ".kk...kk."]
BAG = [".k.k.k.k.", "kNkNkNkNk", "kKNNNKKSk", "kNNNNNKSk", "kNNKNNKSk", "kNNNNNKSk", "kNNNNKKSk", "kKKKKKSSk"]


def dash(f, p):
    d = p.dash
    for y in range(d, N):
        for x in range(N):
            j = y - d
            c = '#5C3C60' if j == 0 else '#3A2648' if j < 3 else '#281A38' if j == 3 else '#1E142E'
            f[(x, y)] = c
    for x in range(22, 46):                                       # the dial, in soft green
        for y in range(d + 5, d + 11):
            q = math.hypot((x - 33.5) / 12, (y - d - 8) / 3.6)
            if q < 1.25:
                f[(x, y)] = mix(f[(x, y)], '#2C8C5C', 0.55 * (1.25 - q))
    for x in range(27, 41):
        for y in range(d + 6, d + 10):
            e = x in (27, 40) and y in (d + 6, d + 9)
            if not e:
                f[(x, y)] = '#54E08C' if y == d + 6 else '#34B070' if y < d + 9 else '#1E7850'
    for x in (30, 33, 37):
        f[(x, d + 8)] = '#0E4434'
    f[(35, d + 6)] = f[(35, d + 7)] = f[(35, d + 8)] = '#FF7850'


def wheel(f, p):
    """The steering wheel's right half, beyond the driver's shoulder."""
    cx, cy = 9, p.dash + 9
    for y in range(p.dash - 4, N):
        for x in range(0, 30):
            q = math.hypot(x - cx, y - cy)
            if 10.2 < q < 14.0:
                f[(x, y)] = INK if q < 11 or q > 13.2 else '#7C5C80' if q > 12 else '#4C3454'


def bench(f, p):
    """The front seat's back, across the foot of the picture."""
    top = 57 + p.car
    for y in range(top, N):
        for x in range(N):
            f[(x, y)] = '#A8404C' if y == top else '#742A40' if y < top + 2 or x % 16 else '#5A2038'


def objects(f, p, k):
    d = p.dash
    rows(f, 22, d - 5, CUPS)
    nod = 1 if (k // 4) % 3 == 1 else 0
    nap = {}
    rows(nap, 36, d + 1, NAPKIN)
    f.update(nap)
    bird = {}
    rows(bird, 29, d - 2, BIRD[4:])
    rows(bird, 29 + nod, d - 6 + nod, BIRD[:4])
    f.update(bird)
    if not 41 <= k < 47:
        rows(f, 36, d - 4, NUT)
    else:
        for x, y in ((38, d + 1), (41, d + 2), (43, d + 1)):
            f[(x, y)] = PAL['K']


def steam(p, k):
    """A slow curl from the cup: its line leans one way and the other, and its top thins out."""
    px = {}
    d = p.dash
    ph = 2 * math.pi * (k // 2 * 2) / 24
    for j in range(13):
        x = 25 + 1.8 * math.sin(j * 0.62 - ph) * min(1, j / 4)
        a = 0.72 * (1 - j / 13) ** 0.7
        px[(round(x), d - 6 - j)] = a
        px[(round(x) + 1, d - 6 - j)] = a * 0.6
    return px


HAT = [".....kkkkkk............",
       "...kkGGGGggkkk.........",
       "..kGGGggGGggggk........",
       "..kGggggdgggGgyk.......",
       "..kggggddggggggyk......",
       "..kggdgdgggggdggk......",
       "..kOOOOooooooooyk......",
       ".kkOOOOoooooooookkk....",
       "kGGgggggggggggggggyyk..",
       "kdddddggggggggggggggyyk",
       ".kkkkddddddddddddddkkk."]
FACE = ["...kbbbbbsfffffffFk.....",
        "...kbbbbssffffffffFk....",
        "...kbbbssffffffffffFk...",
        "...kbbsFfsffffffffffFkk.",
        "...kbbsfqsffffffffffFFFk",
        "...kbbsfqsffffffffffffFk",
        "...kbbbssfffpffBBBBsskk.",
        "....kbbssfffffBBbbbbbk..",
        "....ksssffffffBbbbbbbk..",
        ".....ksssffffffmmffk....",
        "......ksssssfffffkk....."]
CROWN = [".....kkkkkkkkkkk.......", "....kbbfFFFfffffk......", "...kbbbfFFfffffffk....."]
COAT = ["...krrRrrRrrRrrRrk.....",
        "..kkrrrrrrrrrrrrrrk....",
        ".kcckrrRrrRrrRrrRkCk...",
        "kccccrrrrrrrrrrrkCCCk..",
        "kcccccvvrrrrrvvCCCCCCk.",
        "kcvcccccvvvvvccccCCCCCk",
        "kcccvccccccccccvccccCCk",
        "kcccccvccccvccccccvccCk",
        "kvccccccvccccvcccccccck",
        "kcvccccccccccccvcccccck",
        "kcccvccvcccccccccvcccvk"]


def large(f, p, k):
    """The large detective: asleep under his hat, then not."""
    pose = at(HIM, k)
    x, y = -3, 26 + p.car
    breath = 1 if pose == 'sleep' and ((k + 2) % 12) >= 6 else 0
    jump = {'start': -2, 'salute': -1, 'look': -1, 'shrug': 0, 'take': 0}.get(pose, 0)
    rows(f, x, y + (20 if pose == 'shrug' else 21), COAT)
    fy = y + 10 + breath + jump
    for i in range(6, 15):                                        # his neck, when his head goes up
        for j in range(fy + 10, y + 22):
            f[(x + i, j)] = PAL['s'] if 6 < i < 14 else INK
    rows(f, x, fy - 3, CROWN)
    rows(f, x, fy, FACE)
    k_, w = INK, '#FFFFFF'
    if pose in ('sleep', 'eat'):
        for i, j in ((12, 3), (13, 4), (14, 4), (15, 4), (16, 3), (19, 3), (20, 3)):
            f[(x + i, fy + j)] = k_
    else:
        for i in (12, 13, 14, 15, 17, 18, 19):
            for j in (1, 2, 3, 4):
                if (i, j) not in ((12, 1), (12, 4)):
                    f[(x + i, fy + j)] = w
        for i in (14, 18):
            f[(x + i, fy + 2)] = f[(x + i, fy + 3)] = k_
    hat = {'sleep': breath + 1, 'eat': 1, 'start': -6 if p.art else -3, 'salute': -3, 'look': -2, 'shrug': -2, 'take': -1}[pose]
    rows(f, x, y + hat, HAT)
    sleeve, hand = (PAL['C'], PAL['C'], PAL['c']), (PAL['F'], PAL['f'], PAL['s'])
    a, his = (14, y + 26), (HIS_BONE, sleeve, hand)
    if pose == 'salute':
        arm(f, a, (24, y + 9), *his)
    elif pose == 'take':
        if k == 40:
            arm(f, a, (33, y + 18), *his)
        else:
            arm(f, a, (33, y + 18), *his, lambda: rows(f, 33, y + 13, NUT))
    elif pose == 'shrug':
        arm(f, a, (27, y + 19), *his)
    elif pose == 'eat':
        arm(f, a, (20, y + 22), *his, lambda: rows(f, 15, fy + 5, NUT))


HEAD = ["..........kkkk....",
        ".........kHHhhk...",
        ".........khhhhk...",
        ".....kkkkkhhjkk...",
        "...kkHHHHHhhhhhk..",
        "..kHHHhhhhhhhhhjk.",
        "..kHhhhhhhhhhhhjk.",
        "..kEEEEehhhhhhhjk.",
        ".kkkkkkkkkhhhhhjk.",
        ".kllkllllkkkkhhjk.",
        ".kllkllllkeuekhjk.",
        ".kllkllllkeeekhjk.",
        ".kllkllllkeeuhhjk.",
        "kEkkEkkkkeeeuhhjk.",
        "kEEEEEeeeeeeuhjk..",
        ".kEEEEeepeeuuhk...",
        "..kEEEeeeeeukk....",
        "...kkkuuuuuk......"]
JACKET = ["....kTTkuuukTTkk...",
          "...kTttTkkkTttttkk.",
          "..kTttttTTTtttttttk",
          ".kTtttttztttttttttk",
          ".kTtttttztttttttzzk",
          ".kTtttttztttttttzzk",
          ".kTtttttzttttttttzk",
          ".kTtttttzttttttttzk"]


def eyes_of(f, x, y, how):
    """Her eyes behind the big glasses: half shut, shut or wide."""
    lens = [(i, j) for i in (2, 3, 5, 6, 7, 8) for j in (9, 10, 11, 12)]
    for i, j in lens:
        if how in ('shut', 'down') or how == 'half' and j < 11:
            f[(x + i, y + j)] = PAL['E' if j < 11 else 'e']
    if how in ('shut', 'down'):
        for i in (2, 3, 5, 6, 7, 8):
            f[(x + i, y + (11 if how == 'shut' else 12))] = PAL['m'] if i in (5, 8) and how == 'shut' else INK
    else:
        for i in (3, 6, 7):
            f[(x + i, y + 11)] = INK
            if how == 'wide':
                f[(x + i, y + 10)] = INK


def small(f, p, k):
    """The small detective: bored, watching, caught."""
    pose = at(HER, k)
    x, y = 45 - at(LEAN, k), 33 + p.car
    dy = {'duck': 13, 'lower': 0, 'sigh': 1}.get(pose, 0)
    if pose == 'duck' and k in (26, 29):
        dy = 6
    if pose == 'yawn':
        dy = -1
    sleeve, hand = (PAL['T'], PAL['t'], PAL['z']), (PAL['E'], PAL['e'], PAL['u'])
    body = {}
    rows(body, x, y + 18 + max(0, dy), JACKET)
    if pose not in ('watch', 'lower', 'duck'):
        rows(body, x + 2, y + 21 + max(0, dy), GLASSES)
    f.update(body)
    rows(f, x, y + dy, HEAD)
    eyes_of(f, x, y + dy, {'bored': 'half', 'yawn': 'shut', 'lower': 'wide', 'duck': 'wide', 'elbow': 'wide', 'point': 'wide',
                           'sigh': 'down', 'bag': 'down', 'hold': 'wide', 'bite': 'shut'}.get(pose, 'half'))
    fx, fy = x, y + dy
    if pose == 'yawn':
        for i in (2, 3, 4):
            for j in (14, 15, 16):
                f[(fx + i, fy + j)] = PAL['m'] if j < 16 or i == 3 else PAL['p']
    elif pose in ('lower', 'duck', 'elbow', 'point'):
        f[(fx + 3, fy + 15)] = f[(fx + 4, fy + 15)] = f[(fx + 3, fy + 16)] = PAL['m']
    else:
        for i in (2, 3, 4):
            f[(fx + i, fy + 15)] = PAL['u']
    hers = HER_BONE, sleeve, hand
    if pose == 'watch':
        arm(f, (x + 6, y + 21), (x - 2, y + 13), *hers,
            lambda: rows(f, x - 5, y + 7, ["kkkkkkkkk.", "kJXhhXhhkk", "kZXhhXhhhk", "kJXhhXhhkk", "kkkkkkkkk."]))
    elif pose == 'lower':
        arm(f, (x + 6, y + 21), (x - 2, y + 19), *hers,
            lambda: rows(f, x - 6, y + 14, ["kkkkkkkkk.", "kJXhhXhhkk", "kZXhhXhhhk", "kJXhhXhhkk", "kkkkkkkkk."]))
    elif pose == 'elbow':
        arm(f, (x + 3, y + 20), (23 + (k > 31), y + 19), *hers)
    elif pose == 'point':
        arm(f, (x + 3, y + 20), (35, y + 5), *hers)
        f.update(outline({(32, y + 3): PAL['E'], (33, y + 4): PAL['E']}))
    elif pose == 'bag':
        arm(f, (x + 8, y + 20), (x - 2, y + 20), *hers, lambda: rows(f, x - 3, y + 15, BAG))
    elif pose in ('hold', 'bite'):
        low = 4 if pose == 'hold' else 0
        arm(f, (x + 7, y + 21), (x - 2, y + 17 + low), *hers, lambda: rows(f, x - 6, y + 11 + low, WHOLE if low else NUT))


def mirror(own, k):
    """The mirror under the roof: a strip of his face and a strip of hers, with tired eyes."""
    x0, y0 = 21, 2
    for y in range(8):
        for x in range(23):
            if (x in (0, 22)) and y in (0, 7):
                continue
            edge = x in (0, 22) or y in (0, 7)
            own[(x0 + x, y0 + y)] = ('#A89CD0' if y == 0 else '#6C5C90') if edge else '#2A1C40'
    for x in range(30, 35):
        for y in range(0, 2):
            own[(x, y)] = '#4C3454'
    him, her = at(HIM, k), at(HER, k)
    up = him in ('start', 'salute', 'look', 'shrug', 'take')
    for x in range(1, 11):
        for y in range(1, 7):
            own[(x0 + x, y0 + y)] = PAL['g' if y == 1 and not up else 'f']
    for e in (2, 7):
        for i in range(3):
            own[(x0 + e + i, y0 + 2)] = PAL['b']
            if up:
                own[(x0 + e + i, y0 + 5)] = PAL['s']
                own[(x0 + e + i, y0 + 3)] = own[(x0 + e + i, y0 + 4)] = '#FFFFFF'
            else:
                own[(x0 + e + i, y0 + 4)] = INK
                own[(x0 + e + i, y0 + 5)] = PAL['s']
        if up:
            own[(x0 + e + 1, y0 + 3)] = own[(x0 + e + 1, y0 + 4)] = INK
    if her != 'duck':
        for x in range(12, 22):
            for y in range(1, 7):
                own[(x0 + x, y0 + y)] = PAL['h' if y == 1 else 'e']
        wide = her in ('lower', 'elbow', 'point', 'hold')
        shut = her in ('yawn', 'bite', 'sigh', 'bag')
        for e in (12, 17):
            for i in range(5):
                for y in range(2, 7):
                    ring = i in (0, 4) or y in (2, 6)
                    own[(x0 + e + i, y0 + y)] = INK if ring else PAL['l'] if her != 'watch' else PAL['Z' if i + y < 6 else 'J']
            for i in (1, 2, 3):
                if not wide and her != 'watch':
                    own[(x0 + e + i, y0 + 3)] = PAL['e']
                if shut:
                    own[(x0 + e + i, y0 + 4)] = INK
                    own[(x0 + e + i, y0 + 5)] = PAL['e']
            if not shut:
                own[(x0 + e + 2, y0 + 4)] = INK
        for y in range(2, 7):
            own.pop((x0 + 22, y0 + y), None)
            own[(x0 + 22, y0 + y)] = '#6C5C90'


def frame_of_car(f, p):
    """The roof lining over the glass and the posts at its sides."""
    for y in range(0, p.dash):
        w = 2.4 - 2.4 * (y / p.dash)
        for x in (*range(0, 4), *range(60, N)):
            e = min(x, N - 1 - x)
            if e < w:
                f[(x, y)] = '#1C1230' if e < w - 1 else '#3A2648'
    if p.art:
        for x in range(N):
            f[(x, 0)] = '#1C1230'
            f[(x, 1)] = '#4C3454'


# ---- every frame

def compose(art):
    p = Place(art)
    still = street(p)
    halo(still, p)
    frames = []
    for k in range(FRAMES):
        f = dict(still)
        f.update(sign(f, p, k))
        own = {}
        inside(own, p, k)
        f.update(own)
        for x in (19, 45):
            for y in range(p.win, p.sill):
                f[(x, y)] = still[(x, y)]
        f.update(road(p, k))
        wet = {}
        drops(wet, p, k)
        for q, (_, a) in wet.items():
            f[q] = mix(f[q], '#D8E4FF', a)
        for q, a in wiper(p, k).items():
            if q in f and q[1] >= (2 if art else 28):
                f[q] = mix(f[q], '#1C1230', a)
        dash(f, p)
        wheel(f, p)
        objects(f, p, k)
        for q, a in steam(p, k).items():
            if q in f:
                f[q] = mix(f[q], '#FFE8D8', a)
        small(f, p, k)
        large(f, p, k)
        bench(f, p)
        frame_of_car(f, p)
        if art:
            mirror(f, k)
        frames.append({q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N})
    return frames


def lum01(c):
    r = rgb(c)
    return (0.299 * r[0] + 0.587 * r[1] + 0.114 * r[2]) / 255


def steady(frames):
    """Hold the few pixels that a moving edge would turn there, back and there again inside half a second."""
    for p in frames[0]:
        for _ in range(40):
            tone = [255 * lum01(f[p]) for f in frames]
            fast = None
            for step in (6, 9, 11, 13):
                turns = []
                for k in range(FRAMES):
                    d = tone[k] - tone[k - 1]
                    if abs(d) >= step and (not turns or (turns[-1][1] > 0) != (d > 0)):
                        turns.append((k, d))
                turns += [(k + FRAMES, d) for k, d in turns]
                fast = fast or next(((a[0], b[0], c[0]) for a, b, c in zip(turns, turns[1:], turns[2:])
                                     if c[0] - a[0] < 3), None)
            if not fast:
                break
            a, b, c = fast
            for k in range(b, c) if c - b < b - a else range(a, b):
                frames[k % FRAMES][p] = frames[(k - 1) % FRAMES][p]
    return frames


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = [int(v, 16) for v in '0C5C 0B13 2239 0E80 4480 3480 0E82 0CDC 268C 114F 0E47 2ADD 1446 0FF3 2EF9 1480 0B80 1C80 1580 5E80 7080 1BB1 130F 3882 1BD3 122A 311E 1BFE 25D3 43F7 1C80 5C80 7880 1E80 1491 2E85 1E80 7880 5080 1E80 7C80 8880 1F80 8C80 9480 1F9F 1D19 31FD 205D 3144 4F6C 2083 2542 34AB 2180 2D61 37DC 2280 366B 3B81 22A0 4382 5CA5 2380 3F80 3F2A 24F8 12EA 3926 260A 181B 44FD 2783 3409 5670 2876 1AA3 3881 298A 42F9 61B6 2A79 248B 5073 2A86 3073 6C59 2C80 9C80 A480 2D18 16AF 3FA2 2D26 4AB6 6990 2E1C 5755 721E 2E4C 3D77 61DA 2EBB 6BD3 8008 2F30 1BF3 4BB2 2F80 A080 9C80 30B2 2417 3808 30D1 6220 7B39 31D4 7F2A 8EE3 3200 3A8D 4D8A 3226 3343 47D5 329E 735F 881A 3307 88F2 9591 3480 B080 7080 3528 94D8 9F6C 36A7 17E5 45D1 36B7 A023 A7F4 384B AD17 B1E3 3910 B786 B883 3A80 4A80 9C80 3A80 5280 4480 3A80 C380 C180 3A81 2686 487A 3C80 E480 D880 3D00 2A80 60AA 3DF3 38B3 5CF3 3E80 7480 9080 3F8D 1A60 4B83 3F9C 2E93 4332 4056 3527 3F47 4480 4B80 8680 45A1 8F42 96A4 4880 5580 A080 4880 C880 BC80 489D B85A B0CF 48E3 1D90 542B 4A1A 3318 4C4D 4A80 8880 C880 4C80 3480 549A 4EA1 3B21 40FA 5080 3080 2C80 50D4 53F4 6DEE 514C 2A80 6833 5380 C880 C880 53A6 5E78 A3DD 5480 E080 8C80 54A0 1EC0 5AA0 54F1 27CB 59CF 57DE 400D 49EC 5880 9880 9D80 591A 5847 7A0F 5A7F 4C7F 887E 5A8A 207D 3880 5B2A 459C 40AD 5C7C 3C80 6080 5C80 5880 A080 5E43 9EC7 B018 5E80 7A80 5280 5FE0 2AB1 5D15 6025 3899 55B2 6180 AF80 B180 61CE 54C7 5ADC 6347 858D 993A 6384 ECC3 E32C 656C 8EF6 A644 65FA 4D29 422D 6688 9F04 A204 674E B5F0 C10B 6A80 3A80 2880 6B41 5C8B 9309 6C80 8480 DC80 6C80 FF80 F080 6CF3 5083 4A35 6EDD 2F7C 655D 6F80 A380 A580 6F80 B680 AE80 6FEC E480 E4F9 739F 788C 9286 7480 2A80 4080 763A 670B 6B0B 787B 707A 9C80 7917 4468 5CDD 79F8 5B08 4A1B 7A5B 3370 6BEA 7A7D 4A7E 3480 7B58 AE09 C344 7BBF 7BF2 9C16 7C7C 5C8A 807D 7CD1 53F0 549F 7CD5 9012 DD43 7E48 74CA A7CA 816E 6D8F 8013 8280 2E80 3FD5 8280 3B80 2E80 82F2 61E4 4C20 8363 C363 D0D5 83D5 BC2A BA2A 869C 698B 93AD 89C0 6850 4AC3 8A14 4A49 3CB7 8A80 E480 EC80 8AE1 3851 73BE 8C00 86F4 99A2 8C7E 7C84 B081 8C80 2480 3080 8C80 AA80 6880 8E80 5080 2480 8EF3 80A3 8939 9080 A480 A980 91B6 7D78 6680 9207 A27C E2DF 950F 7DD1 7F1B 9513 70F0 4D33 9641 7624 8C19 9668 5881 3A7A 9A80 C580 BB80 9AEA 3D85 7B2C 9B80 B880 B580 A1B3 7A74 4D52 A2A7 B471 EE36 A5EC BD6F B86F A71C AEE6 CA4C A85C 9CA2 D034 A880 4080 4C80 A880 4480 2480 A880 6C80 4480 ABF7 7B28 9624 AC36 96EC A0B6 AF31 CB31 E3CE B080 2880 4080 B080 6880 5080 B080 7080 2C80 B1DA A635 A7F7 B477 E480 FF62 B570 4560 8754 B7F6 82C7 4E95 B852 BAFB D3AD B880 6C80 4880 BA93 7CE2 9D44 BC80 D080 C780 BD22 96D9 7498 BD93 CC5D F636 BF80 4D80 5E80 C07E 3881 4881 C18D 9360 4F7B C247 A29C 89B0 C439 A1FC ABA6 C609 4AF9 8E85 C880 7080 3C80 C880 7880 3880 CD80 EB80 FF80 D052 A3DA 7C4D D080 8080 3880 D28A B160 B52D D4A2 C817 CE2A D4ED A2C9 5136 D708 DB00 F477 D736 AE80 8B3C D880 D480 EC80 D9AC 5121 97B3 DEB3 C14C E7CC E07F 9A80 707F E080 7080 2C80 E080 9880 A880 E122 B04E BA41 E1F9 BE15 9C9B E280 E50E E563 E474 E882 FF80 E480 9A80 6880 E680 B180 5180 E880 4080 4880 E880 4C80 5080 E880 6480 2C80 E880 B680 7A80 EB80 CB80 B180 EC80 A080 D480 EC80 E680 CC80 EE80 E880 F080 F00C 7BD0 783F F076 6A7D 6489 F07B B07B 607E F080 7080 6080 F080 A080 3C80 F12A E3D5 B9D5 F200 A782 4B85 F27E F481 FF80 F2A4 8A36 C636 F366 9575 8F7A F490 EFF9 E85E F67D F101 F406 FF26 DD72 986D FF36 E775 A609 FF49 DB1C 892A FF57 788F 507E FF7C 7C7B B880 FF80 5C80 A880 FF80 6A80 6080 FF80 7800 6D40 FF80 8C80 C480 FF80 A080 5080 FF80 AB80 9E80 FF80 B880 DC80 FF80 C880 9880 FF80 D280 7A80 FF80 D780 7280 FF80 E780 9A80 FF80 F080 D080 FF80 F6D5 F0C4 FF80 FF80 FF80'.split()]
HELD = [HELD[i:i + 3] for i in range(0, len(HELD), 3)]


@functools.lru_cache(None)
def hold(colour):
    """A colour in the nearest of the held ones."""
    near = min(HELD, key=lambda c: sum((v - h // 256 - (h % 256 - 127.5) / 256) ** 2 for v, h in zip(rgb(colour), c)))
    return '#' + ''.join(f'{h // 256:02X}' for h in near)


def paint(v):
    """Print the frames: what never changes goes into the backdrop, the rest into one layer."""
    frames = [{q: hold(c) for q, c in f.items()} for f in steady(compose(v.art))]
    moving = [dict() for _ in frames]
    for p in frames[0]:
        cs = [f[p] for f in frames]
        v.back.put(*p, C(cs[0]))
        if len(set(cs)) > 1:
            assert v.art or not (10 <= p[0] <= 54 and p[1] < 28), f'{p} changes beside the clock'
            for k, c in enumerate(cs):
                moving[k][p] = c
    v.anim('night', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = fk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED)
    fk.paint_kit.finish(problems, code)
