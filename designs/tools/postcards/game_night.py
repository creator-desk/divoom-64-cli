"""game-night, "Card Night": three friends round a kitchen table under a low lamp, for Games IV: Game Night
(2027-09-15, 18:00).

The picture. A kitchen at night, seen from the far side of the table. A wide plum enamel shade hangs on its cord at the top
centre and throws an amber pool on an oiled oak table; the wall behind is dark plum-brown, with a counter, a kettle and a shelf
of three jars. Three friends of today sit at the table: in the middle, facing us, a woman with deep brown skin and short
black natural hair in a blue cardigan; at the left, in profile, a young man with fair skin and auburn hair in a rust jumper
(the dealer); at the right, in profile, an older man with medium brown skin, grey hair and a grey beard in a sage jumper. On
the near edge sit a bowl of popcorn, a plate of crackers and grapes, and two plain mugs.

The game is straight rummy, after pagat.com, "Rummy - Card Game Rules": one 52-card pack without jokers; three players get
seven cards each, dealt one at a time clockwise from the dealer's left; the next card is turned up to start the discard pile
and the rest is the face-down stock; the player at the dealer's left begins. A turn is: draw one card from the stock or the
discard pile, meld if you can, discard one. Runs are three or more cards in sequence in one suit, ace low. Going out in one
turn with the whole hand, without having melded before, is "going rummy" (a house rule pagat lists). Here the woman in the
middle sits at the dealer's left, draws, lays down ace to seven of hearts as one run and discards the two of spades: she
goes rummy on the very first turn. The cards show plain suit pips only, laid out as on real pip cards, with no numerals, no
letters and no court faces; backs are plum with a cream border. Nothing is bet or scored.

Scale. The table is about 1.5 m across in about 48 px, so 3 cm a pixel for the people, the table and the snacks. The cards
are drawn at about twice their true size so a run of pips can be read.

Story, 48 frames of 200 ms. The stock and the discard pile lie between the dealer and the winner, in reach of both; every arm
keeps one length (hers 12.6 px, 38 cm, the men's 17 px, 51 cm, shoulder to wrist) with an elbow, and a shoulder leans in for a far reach.
  0-4    the run of seven hearts lies on the near side of the table; she lays the two of spades she drew on the discard pile
  5-12   she raises her hand in joy; the friend at the right throws in his hand (5-6); the dealer drops his on the stock (6)
         and reaches for the discard pile; she pushes the run and the thrown hand toward him (10-12) and he pulls them in
  13-17  the dealer squares the deck, riffles it in two halves (15-16) and squares it again
  18-39  the deal, one card a frame, to the woman, the friend at the right and the dealer in turn, seven each; the rest of
         the deck stays where it is as the stock
  40-44  the dealer turns the next card up (a three of clubs) to start the discard pile; each player picks up and fans a hand;
         she draws from the stock (43-44)
  45-47  she lays the run down from its right end, the last cards still under her hand
The loop closes on the table itself: at frame 47 the run is half laid and at frame 0 it lies whole, with the same discard pile,
stock and the card in her other hand; nothing appears or vanishes between the two frames. Every card that leaves the table at
the sweep comes back through the dealer's hands and the deal. Hands hold a place for two frames where they can so no pixel
blinks faster than 2 Hz.

Helpers: Tones paints in ramp steps; Fine supersamples a shape six times each way and lays down the majority ramp step; fan()
draws a hand of cards as overlapping strips with a red pip at each corner; limb() keeps arms to length; story() returns everything that moves at a frame.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'game-night'
FRAMES, SPEED = 48, 200
META = {"title": "Card Night", "category": "creative",
        "description": "Card night round the kitchen table under a low plum lamp: the cards are dealt, the hands are fanned, and one friend "
                       "lays down a run of seven hearts to go rummy on the very first turn. #gamenight #cards #pixelart"}
TEXT = ('#FFEEDC', '#F6C88A')

pk.register_ramps({
    # the kitchen wall in the lamp's shadow, plum-brown
    'gn_cards_wall': pk.make_ramp(['#0E0812', '#1C0F1E', '#2C1828', '#422434', '#62383E', '#8E5A4E']),
    # the lamp's shade, plum enamel, and its glow and bulb
    'gn_cards_shade': pk.make_ramp(['#1A0A1E', '#34143A', '#561E58', '#7A3274', '#A65490', '#D490B4']),
    'gn_cards_glow': pk.make_ramp(['#3A1A10', '#7A3C16', '#B8661E', '#E6982E', '#FCCE6A', '#FFF4D4']),
    # the table, oiled oak in lamplight
    'gn_cards_wood': pk.make_ramp(['#1E0E10', '#3E1E18', '#68381E', '#985A28', '#C68840', '#EAC07A']),
    # cards: the face (cream to white), the back (plum with a cream border), heart red and spade black
    'gn_cards_face': pk.make_ramp(['#4A3A40', '#8A7470', '#BCA894', '#E2D4BC', '#F6ECD8', '#FFFCF2']),
    'gn_cards_back': pk.make_ramp(['#1E0C26', '#3C1648', '#5E2266', '#82347E', '#A85098', '#D088B8']),
    'gn_cards_red': pk.make_ramp(['#3A0810', '#6E0E1A', '#A81826', '#D42C34', '#F0604E', '#FFA088']),
    'gn_cards_ink': pk.make_ramp(['#08060A', '#141018', '#221C26', '#36303A', '#544C56', '#7A727A']),
    # skin: the winner (deep brown), the dealer (fair), the friend at the right (medium brown)
    'gn_cards_skin_w': pk.make_ramp(['#1A0C0A', '#341A14', '#54301E', '#764428', '#9A6038', '#C08458']),
    'gn_cards_skin_d': pk.make_ramp(['#2E1816', '#5C3428', '#94604A', '#C68C6E', '#E6B492', '#FAD8BC']),
    'gn_cards_skin_r': pk.make_ramp(['#24120C', '#4A2616', '#784424', '#A2663A', '#C48A56', '#E2B07C']),
    'gn_cards_hair': pk.make_ramp(['#060408', '#120C12', '#22161C', '#36242A', '#52383A', '#765650']),
    'gn_cards_auburn': pk.make_ramp(['#1C0806', '#3A1208', '#5E200C', '#86361A', '#B05A30', '#D8885A']),
    'gn_cards_grey': pk.make_ramp(['#2A2630', '#4A4652', '#6E6A74', '#9A96A0', '#C4C0C6', '#ECE8EA']),
    # clothes: the winner's blue cardigan, the dealer's rust jumper, the friend's sage shirt
    'gn_cards_blue': pk.make_ramp(['#0A1028', '#14224A', '#22386E', '#345494', '#5478B4', '#8EA8D4']),
    'gn_cards_rust': pk.make_ramp(['#22080A', '#481410', '#782416', '#A43C20', '#C8603A', '#E89466']),
    'gn_cards_sage': pk.make_ramp(['#10180E', '#22301C', '#3A4C2E', '#566C42', '#7A8E5E', '#A8B888']),
    # snacks: popcorn, a blue-grey bowl, a cream plate, crackers, grapes; mugs
    'gn_cards_corn': pk.make_ramp(['#4A3418', '#8A6630', '#C49A50', '#E8C77C', '#F8E4AA', '#FFF8E0']),
    'gn_cards_bowl': pk.make_ramp(['#0C141E', '#182838', '#284258', '#3E6078', '#628498', '#9AB4C2']),
    'gn_cards_grape': pk.make_ramp(['#12061A', '#28102E', '#441C48', '#643064', '#8A4A82', '#B678A8']),
    'gn_cards_terra': pk.make_ramp(['#24080A', '#4C1812', '#7E2E1C', '#AA4A2A', '#CE7046', '#EEA47A']),
})
WALL, SHADE, GLOW, WOOD, FACE, BACK, RED, INK = ('gn_cards_' + w for w in 'wall shade glow wood face back red ink'.split())
SKIN_W, SKIN_D, SKIN_R, HAIR, AUBURN, GREY = ('gn_cards_' + w for w in 'skin_w skin_d skin_r hair auburn grey'.split())
BLUE, RUST, SAGE, CORN, BOWL, GRAPE, TERRA = ('gn_cards_' + w for w in 'blue rust sage corn bowl grape terra'.split())


def colours(name, step):
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step per pixel, so light is laid on along each material's own ramp and never greys."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by, only=None):
        on = on & (self.step >= 0)
        if only is not None:
            on &= np.isin(self.name, [self.index(n) for n in only])
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def is_(self, name):
        return self.name == self.index(name)

    def sprite(self, rows, x0, y0, legend):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 2) / 2)[on]


S = 6
FN = N * S


class Fine:
    """A canvas six times finer: each pixel goes whole to the material covering most of it."""

    def __init__(self):
        self.mat = np.full((FN, FN), -1, np.int16)
        self.step = np.zeros((FN, FN), np.float32)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def fill(self, on, box, name, step):
        x0, y0, x1, y1 = box
        self.mat[y0:y1, x0:x1][on] = self.index(name)
        self.step[y0:y1, x0:x1][on] = step

    def poly(self, pts, name, step):
        pts = [(x * S, y * S) for x, y in pts]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, y0 = max(0, int(min(xs))), max(0, int(min(ys)))
        x1, y1 = min(FN, int(max(xs)) + 2), min(FN, int(max(ys)) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = np.mgrid[y0:y1, x0:x1] + 0.5
        on = np.zeros(fx.shape, bool)
        j = len(pts) - 1
        for i, (xi, yi) in enumerate(pts):
            xj, yj = pts[j]
            if yi != yj:
                on ^= ((yi > fy) != (yj > fy)) & (fx < (xj - xi) * (fy - yi) / (yj - yi) + xi)
            j = i
        self.fill(on, (x0, y0, x1, y1), name, step)

    def rod(self, a, b, ra, rb, name, step):
        (ax, ay), (bx, by) = a, b
        r = max(ra, rb)
        x0, y0 = max(0, int((min(ax, bx) - r) * S)), max(0, int((min(ay, by) - r) * S))
        x1, y1 = min(FN, int((max(ax, bx) + r) * S) + 2), min(FN, int((max(ay, by) + r) * S) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = (np.mgrid[y0:y1, x0:x1] + 0.5) / S
        dx, dy = bx - ax, by - ay
        t = np.clip(((fx - ax) * dx + (fy - ay) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        self.fill(np.hypot(fx - ax - t * dx, fy - ay - t * dy) < ra + (rb - ra) * t, (x0, y0, x1, y1), name, step)

    def ellipse(self, cx, cy, rx, ry, name, step):
        x0, y0 = max(0, int((cx - rx) * S)), max(0, int((cy - ry) * S))
        x1, y1 = min(FN, int((cx + rx) * S) + 2), min(FN, int((cy + ry) * S) + 2)
        if x1 <= x0 or y1 <= y0:
            return
        fy, fx = (np.mgrid[y0:y1, x0:x1] + 0.5) / S
        self.fill(((fx - cx) / rx) ** 2 + ((fy - cy) / ry) ** 2 < 1, (x0, y0, x1, y1), name, step)

    def lay(self, T, full=0.5):
        cells = self.mat.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        steps = self.step.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
        k = len(self.names)
        if k == 0:
            return
        share = np.stack([(cells == i).sum(-1) for i in range(k)])
        best = share.argmax(0)
        cover = share.sum(0)
        for i, name in enumerate(self.names):
            on = (best == i) & (cover >= full * S * S)
            if on.any():
                mine = cells == i
                mean = (steps * mine).sum(-1) / np.maximum(mine.sum(-1), 1)
                T.put(on, name, mean)


def lerp(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def ip(v):
    return int(math.floor(v + 0.5))


# ---- where things are: the art first; the face moves the whole table and its people down 12 rows, under the clock

def layout(art):
    dy = 0 if art else 12
    te = 29 + dy
    return dict(
        dy=dy, te=te, lamp=0 if art else -6,
        head_w=(28, 13 + dy),                       # the winner's head, its top left
        head_d=(3, 11 + dy), head_r=(55, 11 + dy),  # the dealer at the left end, the friend at the right end, in profile
        spread=(13, te + 14),                       # the run's left card, top left: on the near side, in front of the winner
        pile_w=(28, te + 3), pile_r=(44, te + 5), pile_d=(8, te + 8),     # where each player's dealt cards land
        toss=(46, te + 7),                          # where the friend at the right throws in his hand
        gather=(14, te + 6),                        # where the dealer gathers and deals; what is left there is the stock
        stock=(14, te + 6), discard=(20, te + 6),   # in reach of the dealer and of the winner at his left
        bowl=(9, 58) if art else (6, 61), plate=(55, 58) if art else (57, 62),
        mug_w=(43, te + 13), mug_d=(19, te + 22) if art else None,
        grip_d=(11, te + 2), grip_r=(50, te + 5), grip_w=(35, te + 2),
    )


# ---- the room

def room(art):
    L = layout(art)
    T = Tones()
    te = L['te']
    # the wall: plum-brown, darkest at the top corners, a soft cone of lamplight under the shade (on the face only below the date)
    cone = np.clip(1 - np.abs(XX - 31.5) / (6 + 0.55 * np.clip(YY - 8 - L['lamp'], 0, None)), 0, 1) * np.clip((YY - 9 - L['lamp']) / 6, 0, 1)
    if not art:
        cone *= np.clip((YY - 25) / 5, 0, 1)
    T.put(np.ones((N, N), bool), WALL, 2.2 - 0.6 * np.clip(np.hypot(XX - 31.5, YY - 10) / 40, 0, 1) + 1.3 * cone)
    # the kitchen counter behind the table: a pale edge, dark cupboard doors with plain seams
    cy = 23 + L['dy']
    T.put((YY == cy), WOOD, 4.6)
    T.put((YY > cy) & (YY < te), WALL, 1.6)
    for x in (16, 26, 37, 47):
        T.put((XX == x) & (YY > cy + 1) & (YY < te), WALL, 0.8)
    # a kettle on the counter at the right, jars on a shelf at the left
    kx, ky = 44, cy
    T.sprite(['..hh...',
              '.kkkk..',
              'kkKkkkn',
              'kKkkkk.',
              'kkkkkk.'], kx, ky - 5, dict(h=(INK, 3.4), k=(GREY, 3.0), K=(GREY, 5.6), n=(GREY, 2.4)))
    sy = 16 + L['dy']
    T.put((YY == sy) & (XX >= 11) & (XX <= 17), WOOD, 3.6)
    for x, h, ramp, st in ((11, 4, CORN, 3.4), (13, 3, TERRA, 3.6), (15, 5, BOWL, 3.4)):
        T.put((XX >= x) & (XX <= x + 1) & (YY < sy) & (YY >= sy - h), ramp, st)
        T.dot(x, sy - h, ramp, st + 1.6)
    # the table: oiled oak, the far edge on one row, a pool of light under the lamp
    top = YY > te
    pool = np.hypot((XX - 31.5) / 34, (YY - te - 10) / 22)
    T.put(top, WOOD, np.clip(6.6 - 3.4 * pool, 2.4, 6.6))
    T.put(YY == te, WOOD, 6.4)
    # grain: long level streaks, a quarter step, placed by a fixed noise
    rnd = np.random.RandomState(3)
    for _ in range(26):
        y = rnd.randint(te + 2, N)
        x0 = rnd.randint(-10, 60)
        ln = rnd.randint(6, 16)
        T.lift(top & (YY == y) & (XX >= x0) & (XX < x0 + ln), -0.5)
    return T


def lamp(T, art):
    """A wide flat plum shade on a short cord, centred and symmetrical, its open underside glowing."""
    d = layout(art)['lamp']
    rows = [(27, 36), (24, 39), (22, 41), (21, 42), (20, 43)]
    T.put((XX >= 31) & (XX <= 32) & (YY < 3 + d), INK, 2.4)
    T.put((XX >= 29) & (XX <= 34) & (YY == 2 + d), SHADE, 3.0)
    for j, (a, b) in enumerate(rows):
        y = 3 + d + j
        for x in range(a, b + 1):
            u = abs(x - 31.5) / (b - 31.5)
            T.dot(x, y, SHADE, 5.0 - 2.2 * u ** 2 - 0.3 * j)
    T.put((YY == 8 + d) & (XX >= 20) & (XX <= 43), SHADE, 2.6)
    T.put((YY == 9 + d) & (XX >= 22) & (XX <= 41), GLOW, 6.4)
    T.put((YY == 9 + d) & (XX >= 28) & (XX <= 35), GLOW, 8.2)
    T.put((YY == 9 + d) & (XX >= 30) & (XX <= 33), GLOW, 9.4)


# ---- cards, hand-set blocks: a face 5 x 7 (cream edge, white face, pips), a back 5 x 6 (cream edge, plain plum)

ACE = [(0, 1), (2, 1), (0, 2), (1, 2), (2, 2), (1, 3)]                      # one large heart in the middle
PIPS = {1: ACE, 2: [(1, 0), (1, 4)], 3: [(1, 0), (1, 2), (1, 4)], 4: [(0, 0), (2, 0), (0, 4), (2, 4)],
        5: [(0, 0), (2, 0), (0, 4), (2, 4), (1, 2)], 6: [(0, 0), (0, 2), (0, 4), (2, 0), (2, 2), (2, 4)],
        7: [(0, 0), (0, 2), (0, 4), (2, 0), (2, 2), (2, 4), (1, 1)]}


def shadow(T, x, y, w):
    T.lift((YY == y) & (XX >= x) & (XX < x + w), -1.4, only=[WOOD])


def face_up(T, x, y, rank, suit=RED):
    x, y = ip(x), ip(y)
    shadow(T, x + 1, y + 7, 5)
    T.put((XX >= x) & (XX < x + 5) & (YY >= y) & (YY < y + 7), FACE, 6.6)
    T.put((XX >= x + 1) & (XX < x + 4) & (YY >= y + 1) & (YY < y + 6), FACE, 9.2)
    for i, j in PIPS[rank]:
        T.dot(x + 1 + i, y + 1 + j, suit, 5.0 if suit == RED else 1.0)


def face_down(T, x, y, thick=0, air=False):
    """A card or a pile lying face down; thick: rows of the pile's near side; air: a card in flight, with no shadow."""
    x, y = ip(x), ip(y)
    if not air:
        shadow(T, x + 1, y + 6 + thick, 5)
    T.put((XX >= x) & (XX < x + 5) & (YY >= y) & (YY < y + 6), FACE, 7.0)
    T.put((XX >= x + 1) & (XX < x + 4) & (YY >= y + 1) & (YY < y + 5), BACK, 3.6)
    for k in range(thick):
        T.put((XX >= x) & (XX < x + 5) & (YY == y + 6 + k), FACE, 4.4 - k)


FAN_TOPS = (3, 1, 0, 1, 2)      # each card's top above the fan's lowest top, left to right: the arc of a fanned hand


def fan(T, gx, gy, lean=0.0, n=5, cw=4, ch=5, step=2):
    """A hand of n cards held up in a fan above the grip (gx, gy), seen from the side: pale cards overlapping to the right, each
    showing a strip with a thin soft shadow down its left edge and one red pip at its top corner (no dark pips: two dark
    dots side by side read as eyes). lean
    (radians, + to the right) shears the fan the way the hand tips it."""
    x0 = ip(gx - (step * (n - 1) + cw) / 2)
    yb = ip(gy) - 1
    tilt = int(round(lean * 5))
    for i in range(n):
        x = x0 + step * i
        top = yb - ch - FAN_TOPS[i] + (tilt * (i - n // 2) // n)
        for yy in range(top, yb + 1):
            for xx in range(x, x + cw):
                edge = xx == x and i > 0 and yy > top
                T.dot(xx, yy, FACE, 5.8 if edge else 8.6)
        T.dot(x + 1, top + 1, RED, 4.8)


# ---- snacks and mugs

def bowl(T, F, x, y):
    """A blue-grey bowl heaped with popcorn."""
    F.ellipse(x, y, 7.0, 3.2, BOWL, 3.2)
    F.poly([(x - 7, y), (x + 7, y), (x + 5.2, y + 4.2), (x - 5.2, y + 4.2)], BOWL, 4.0)
    F.ellipse(x, y - 0.6, 6.2, 2.6, CORN, 6.0)
    F.ellipse(x - 0.5, y - 1.8, 4.6, 2.4, CORN, 7.0)
    F.lay(T)
    T.put((YY == ip(y + 4.2)) & (XX >= x - 4) & (XX <= x + 4), WOOD, 1.8)
    for k, (dx, dy) in enumerate(((-4, -1), (-1, -3), (2, -2), (4, -1), (0, -1), (-2, 0), (3, 0), (-5, 0), (1, -4))):
        T.dot(x + dx, y + dy, CORN, 9.0 if k % 2 else 4.6)


def plate(T, F, x, y):
    """A cream plate of round crackers and a small bunch of grapes."""
    F.ellipse(x, y, 7.2, 3.0, FACE, 6.8)
    F.ellipse(x, y, 5.6, 2.1, FACE, 8.0)
    F.lay(T)
    T.put((YY == ip(y + 3)) & (XX >= x - 5) & (XX <= x + 5), WOOD, 1.8)
    for cx, cy in ((-3.5, -0.5), (-1.5, 0.4), (-4.2, 1.0)):
        F2 = Fine()
        F2.ellipse(x + cx, y + cy, 1.8, 1.1, CORN, 5.2)
        F2.lay(T)
    T.sprite(['.gg.', 'gGgg', 'gggG', '.gg.'], ip(x + 1), ip(y - 2), dict(g=(GRAPE, 4.0), G=(GRAPE, 6.6)))
    T.dot(x + 2, y - 3, SAGE, 4.0)


def mug(T, x, y, ramp):
    T.sprite(['.mmmm.', 'mddddm', 'MmmmmMh', 'Mmmmmm.h', 'Mmmmmmh', '.mmmm.'], x, y,
             dict(m=(ramp, 4.6), M=(ramp, 6.4), d=(ramp, 1.6), h=(ramp, 3.6)))
    shadow(T, x + 1, y + 6, 5)


# ---- people. Heads drawn by hand: h hair, H its lamplit top, s skin, S its lit side, e eye, n a half-step darker mouth or neck shade

HEAD_W = [                     # the winner, facing us: short natural black hair, deep brown skin, lit from the lamp above
    '.hhHhh.',
    'hhHHHhh',
    'hhhhhhh',
    'hsSSSsh',
    'hsEsEsh',
    '.sssss.',
    '.sskss.',
    '..sss..',
    '..nnn..',
]
HEAD_D = [                     # the dealer, a young man with auburn hair, facing right
    '.hhhh..',
    'hhHHHh.',
    'hhhhhhh',
    'hhhsSSS',
    'hkssesN',
    'hhsSSSs',
    '.sssSs.',
    '..sss..',
    '..nn...',
]
HEAD_R = [                     # the friend at the right, an older man with grey hair and a short grey beard, facing left
    '..hhhh.',
    '.hHHHhh',
    'hhhhhhh',
    'SSSsshh',
    'NEsskhh',
    'ssssshh',
    '.gggsg.',
    '..ggg..',
    '...nn..',
]
PEOPLE = {
    'w': dict(head=HEAD_W, skin=SKIN_W, hair=HAIR, cloth=BLUE, hs=(2.2, 5.6), ss=(4.4, 6.6)),
    'd': dict(head=HEAD_D, skin=SKIN_D, hair=AUBURN, cloth=RUST, hs=(3.0, 6.0), ss=(4.4, 6.4)),
    'r': dict(head=HEAD_R, skin=SKIN_R, hair=GREY, cloth=SAGE, hs=(4.6, 7.4), ss=(4.4, 6.6), beard=4.8),
}


def head(T, who, x, y):
    P = PEOPLE[who]
    h0, h1 = P['hs']
    s0, s1 = P['ss']
    T.sprite(P['head'], x, y, dict(h=(P['hair'], h0), H=(P['hair'], h1), s=(P['skin'], s0), S=(P['skin'], s1), N=(P['skin'], s1 + 0.6),
                                   e=(HAIR, 0.6), E=(P['skin'], s0 - 1.0), n=(P['skin'], s0 - 1.0), k=(P['skin'], s0 - 0.6),
                                   g=(GREY, P.get('beard', 6.0))))


# palm-down hands: l skin, L lit knuckles, m shade, t thumb, w the darker wrist
HAND_DOWN = [                  # a hand on the table seen from above, fingers away from the wrist (downward on the panel)
    '.ww.',
    'twll',
    'tlLl',
    '.lll',
    '.ll.']
HAND_SIDE = [                  # a side friend's hand reaching to the right, thumb on top
    '..tt.',
    'wwlLl',
    'wwlll',
    '.mmm.']


def hand(T, rows, x, y, skin, flip=False):
    if flip:
        rows = [r[::-1] for r in rows]
    T.sprite(rows, x, y, dict(l=(skin, 5.8), L=(skin, 7.0), m=(skin, 4.0), t=(skin, 5.0), w=(skin, 3.8)))


def torso_w(T, F, L, st):
    """The winner across the table: shoulders and a blue cardigan down to the table's far edge, on a chair whose back shows. A
    shoulder that leans in for a far reach takes the cardigan with it."""
    x, y = L['head_w']
    cx = x + 3.5
    sh = y + 9.5
    (rx, ry), (lx, ly) = [next(limb(L, h)[1] for h in st['hands'] if h[:2] == ('w', which)) for which in 'RH']
    F.poly([(cx - 9.6 + rx, sh + 2 + ry), (cx - 7 + rx, sh - 0.6 + ry), (cx - 2.2, sh - 0.6), (cx + 2.2, sh - 0.6), (cx + 7 + lx, sh - 0.6 + ly),
            (cx + 9.6 + lx, sh + 2 + ly), (cx + 10.4, L['te'] + 1), (cx - 10.4, L['te'] + 1)], BLUE, 4.2)
    F.poly([(cx - 2.2, sh - 0.6), (cx + 2.2, sh - 0.6), (cx, sh + 3.0)], SKIN_W, 4.2)
    F.poly([(cx - 13, sh + 1), (cx - 10.5, sh + 1), (cx - 10.5, L['te'] + 1), (cx - 13, L['te'] + 1)], WOOD, 1.8)     # the chair's back posts
    F.poly([(cx + 10.5, sh + 1), (cx + 13, sh + 1), (cx + 13, L['te'] + 1), (cx + 10.5, L['te'] + 1)], WOOD, 1.8)


def torso_side(T, F, L, who):
    """A side friend seated at the table's end in profile, a chair back behind, the jumper down past the table's edge."""
    x, y = L['head_' + who]
    s = 1 if who == 'd' else -1
    cloth = PEOPLE[who]['cloth']
    nx = x + (3 if s > 0 else 3)
    sh = y + 9
    bx = nx - 4.5 * s                       # the back's line
    fx = nx + 4.5 * s                       # the chest's line
    F.poly([(bx - 1.6 * s, sh - 6), (bx - 0.4 * s, sh - 6), (bx - 0.4 * s, L['te'] + 14), (bx - 1.6 * s, L['te'] + 14)], WOOD, 2.2)
    F.poly([(nx - 2 * s, sh - 0.4), (nx + 2.5 * s, sh - 0.4), (fx + 0.5 * s, sh + 4), (fx + 0.8 * s, L['te'] + 12), (bx - 0.2 * s, L['te'] + 12),
            (bx - 0.5 * s, sh + 2)], cloth, 4.2)


def arm(F, a, b, c, skin, cloth, r=1.2, by=0.0):
    """Shoulder a, elbow b, wrist c: a sleeve to the wrist, a step lighter than the body behind it, with a darker cuff."""
    F.rod(a, b, r + 0.2, r, cloth, 5.4 + by)
    F.rod(b, c, r, r * 0.9, cloth, 6.0 + by)
    d = math.hypot(c[0] - b[0], c[1] - b[1]) + 1e-9
    cuff = (c[0] - (c[0] - b[0]) / d * 0.9, c[1] - (c[1] - b[1]) / d * 0.9)
    F.rod(cuff, c, r * 0.95, r * 0.9, cloth, 3.4 + by / 2)


# ---- the story, frame by frame (48 frames at 200 ms)
# 0      the run of seven hearts lies spread where she slapped it; her hand lifts off its end
# 1-2    she lays her last card, the two of spades, on the discard pile: she has gone out
# 3-9    her hand up in joy; the friend at the right throws in his hand (6-7), the dealer puts his down (7)
# 9-16   the dealer sweeps the run, the stock, the discard and the thrown-in hand to him, gathers them and turns them face down
# 17-20  a riffle: two halves under his two hands, then one deck
# 21-41  he deals seven cards each, one a frame: to her, to the friend at the right, to himself
# 42-44  the rest goes face down in the middle as the stock, and its top card is turned up beside it
# 43-46  each picks up and fans their cards; she draws from the stock
# 47     she slaps her hand down face up and sweeps it into a run; frame 0 again

DEAL0 = 18
ORDER = 'wrd'


def deal_cards(f, L):
    """Cards in flight and the size of each pile at frame f: ([(x, y)], {who: count})."""
    G = L['gather']
    fly, count = [], {w: 0 for w in ORDER}
    if f < DEAL0:
        return fly, count
    for k in range(21):
        r = DEAL0 + k
        who = ORDER[k % 3]
        to = L['pile_' + who]
        steps = dict(w=2, r=3, d=2)[who]
        t = (f - r + 1) / steps
        if f < r:
            continue
        if t >= 1:
            count[who] += 1
        else:
            fly.append(lerp(G, to, t))
    return fly, count


def tween(f, keys):
    """A position from a table of (frame, (x, y)) keys, held between them."""
    out = keys[0][1]
    for k, at in keys:
        if f >= k:
            out = at
    return out


def story(f, L):
    """Everything that moves, at frame f. Every hand stays within arm's reach of its shoulder; a hand holds each place for two
    frames where it can, and does not come back over a pixel it has just left within three frames."""
    te, sx, sy = L['te'], *L['spread']
    cx = L['head_w'][0] + 3.5
    G, S, X, Tz = L['gather'], L['stock'], L['discard'], L['toss']
    st = dict(spread=[], piles=[], ups=[], fans=[], hands=[], fly=[])
    run = [(sx + 4 * i, sy, 7 - i) for i in range(7)]

    def to_g(at, late=False):
        """A thing swept to the dealer: half way at frames 11-12 (pushed by the winner) or 12 (pulled by the dealer), there at 13."""
        t = 0.0 if f <= (11 if late else 10) else (0.5 if f <= 12 else 1.0)
        return lerp(at, G, t)
    # the run: whole from 0 to 10, pushed and pulled to the dealer in 11-13; laid from its right end at 45-47
    if f <= 12:
        st['spread'] = [(*to_g((x, y)), r) for x, y, r in run]
    elif f == 47:
        st['spread'] = run[5:]
        st['ups'].append(((sx + 16, sy), 3, RED))
    if 45 <= f <= 46:
        st['piles'].append(((sx + 23, sy), 0))
    # the stock: what is left of the deck after the deal (from 40); the dealer drops his own hand on it at 6 and gathers there.
    # The discard pile beside it (from 42), pulled in by the dealer with the rest
    if f <= 12 or f >= 40:
        st['piles'].append((S, 1))
    if f <= 12 or f >= 42:
        top = 3 if (f >= 42 or f <= 2) else 2   # the three of clubs turned up after the deal, then her two of spades on it
        st['ups'].append((to_g(X, True) if f <= 12 else X, top, INK))
    if f == 41:
        st['fly'].append(lerp(S, X, 0.5))
    # the friend at the right throws in his hand (5: in the air, 6: down); the winner pushes it along with the run
    if f == 5:
        st['piles'].append((lerp(L['grip_r'], Tz, 0.5), 0))
    elif 6 <= f <= 12:
        st['piles'].append((to_g(Tz, True), 0))
    # the dealer puts his own hand down where he gathers (6); the gathered deck, face down (13-14), riffled (15-16), squared (17)
    if 13 <= f <= 14 or 17 <= f <= 39:
        st['piles'].append((G, 1 if f < 35 else 0))
    if 15 <= f <= 16:
        st['piles'].append(((G[0], G[1] - 3), 0))
        st['piles'].append(((G[0], G[1] + 3), 0))
    # the deal, one card a frame
    fly, count = deal_cards(f, L)
    st['fly'] += fly
    for who in ORDER:
        if count[who] and not (who == 'w' and f >= 40) and not (who == 'r' and f >= 42) and not (who == 'd' and f >= 44):
            st['piles'].append((L['pile_' + who], 1 if count[who] >= 4 else 0))
    # the winner: R her right hand (our left) discards and draws; H her left hand cheers, pushes, holds her cards and lays the run
    rest_r, rest_h = (cx - 9, te + 1), (cx + 6, te + 2)
    near_r = rest_r
    up = (45, te - 13)
    st['hands'].append(('w', 'R', tween(f, [(0, near_r), (2, lerp(near_r, X, 0.5)), (3, (X[0] + 1, X[1] - 1)), (5, rest_r),
                                            (43, (S[0] + 1, S[1] - 1)), (45, rest_r)])))
    if f <= 1 or f >= 45:                       # the card she drew at 43-44: the two of spades she then discards
        st['ups'].append(((near_r[0] + 1, near_r[1] + 1), 2, INK))
    if f == 2:
        st['ups'].append((lerp((near_r[0] + 1, near_r[1] + 1), X, 0.5), 2, INK))
    push0 = (sx + 26, sy - 4)
    push1 = (30, te + 8)
    st['hands'].append(('w', 'H', tween(f, [(0, (sx + 21, sy - 4)), (2, rest_h), (5, (45, te - 6)), (6, up), (9, (cx + 8, te + 4)),
                                            (10, push0), (11, push1), (13, rest_h), (38, L['pile_w']), (40, L['grip_w']),
                                            (45, (sx + 24, sy - 4)), (47, (sx + 21, sy - 4))])))
    if 40 <= f <= 44:
        st['fans'].append(('w', L['grip_w'], 0.15))
    # the friend at the right
    gr = L['grip_r']
    st['hands'].append(('r', 'R', tween(f, [(0, gr), (5, lerp(gr, Tz, 0.5)), (6, Tz), (8, (gr[0] + 1, gr[1] + 1)), (40, L['pile_r']), (42, gr)])))
    if f <= 4 or f >= 42:
        st['fans'].append(('r', gr, -0.2))
    # the dealer: his near hand all through, his far hand for the riffle; he reaches only the near end of the run
    gd = L['grip_d']
    pull = (15, te + 9)
    st['hands'].append(('d', 'R', tween(f, [(0, gd), (6, G), (8, (X[0] + 1, X[1])), (10, pull), (13, G), (15, (G[0], G[1] + 3)), (17, G),
                                            (40, (X[0] - 1, X[1] + 1)), (42, L['pile_d']), (44, gd)])))
    # the side friends' far hands lie on the table beyond the near ones, or behind the cards they hold; the dealer's holds the far half in the riffle
    st['hands'].append(('d', 'F', (G[0], G[1] - 3) if 15 <= f <= 16 else (13, te - 1) if f <= 5 or f >= 42 else (16, te + 1)))
    st['hands'].append(('r', 'F', (52, te) if f <= 4 or f >= 42 else (46, te + 1)))
    if f <= 5 or f >= 44:
        st['fans'].append(('d', gd, 0.2))
    return st


HAND_UP = [                    # a hand raised in joy, palm toward us, fingers together, thumb out
    '.ll.',
    'llll',
    'lLll',
    'llllt',
    '.ww.']


BONE = dict(w=6.3, d=8.5, r=8.5)     # upper arm, and elbow to wrist, in px: one length in every pose (12.6 px, 38 cm; 17 px, 51 cm)
LEAN = 3.2                           # how far a shoulder leans in, at most


def limb(L, held):
    """One arm to the hand it ends in: (shoulder, elbow, wrist), and how far the shoulder leans in for the reach."""
    who, which, (x, y) = held
    px, py = L['head_' + who]
    bone = BONE[who]
    if who == 'w':
        side = -1 if which == 'R' else 1
        a = (px + 3.5 + 7.2 * side, py + 11.1)
        w = (x + 1.5, y + (4 if y < L['te'] - 4 else 0))
        out = (side, 0.5)                    # her elbows go out to the sides
    else:
        s = 1 if who == 'd' else -1
        a = (px + 3 + (2.5 if which == 'F' else 1.0) * s, py + (10 if which == 'F' else 11))
        w = (x - 0.5 * s, y + 1.5)
        out = (-s, 1.0)                      # theirs hang down and back
    dx, dy = w[0] - a[0], w[1] - a[1]
    d = math.hypot(dx, dy)
    k = max(0.0, d - 2 * bone)
    assert k <= LEAN, (held, d)
    lean = (dx / d * k, dy / d * k)
    a = (a[0] + lean[0], a[1] + lean[1])
    off = math.sqrt(max(0.0, bone ** 2 - ((d - k) / 2) ** 2))
    if out[0] * dy - out[1] * dx < 0:
        off = -off
    m = lerp(a, w, 0.5)
    return (a, (m[0] + dy / d * off, m[1] - dx / d * off), w), lean


def far_arms(F, L, st):
    """The side friends' far arms, behind their bodies and a step darker than the near ones."""
    for held in st['hands']:
        if held[1] == 'F':
            P = PEOPLE[held[0]]
            arm(F, *limb(L, held)[0], P['skin'], P['cloth'], 1.25, -1.2)


def arms(T, L, st):
    """Sleeves from each shoulder to its hand, then the hands and the fans they hold."""
    F = Fine()
    marks = []
    for held in sorted(st['hands'], key=lambda h: h[1] != 'F'):
        who, which, (x, y) = held
        P = PEOPLE[who]
        if which == 'F':                     # a far hand lies under the near arms and the cards; its sleeve is drawn already
            hand(T, HAND_SIDE, ip(x - 2), ip(y), P['skin'], who == 'r')
            continue
        arm(F, *limb(L, held)[0], P['skin'], P['cloth'], 1.3 if who == 'w' else 1.25)
        if who == 'w':
            marks.append(('up' if y < L['te'] - 4 else 'down', x, y, P['skin'], False))
        else:
            marks.append(('side', x - 2, y, P['skin'], who == 'r'))
    for who, (gx, gy), lean in st['fans']:
        F.lay(T)
        F = Fine()
        fan(T, gx + 0.5, gy - 0.5, lean)
    F.lay(T)
    for kind, x, y, skin, flip in marks:
        if kind == 'down':
            hand(T, HAND_DOWN, ip(x), ip(y), skin)
        elif kind == 'up':
            hand(T, HAND_UP, ip(x), ip(y), skin)
        else:
            hand(T, HAND_SIDE, ip(x), ip(y), skin, flip)


def look(frames, out):
    from PIL import Image
    os.makedirs(out, exist_ok=True)
    ims = []
    for art in (False, True):
        for f in frames:
            im = np.zeros((N, N, 3))
            picture(art, f).lay(im)
            ims.append(np.clip(im, 0, 255).astype('uint8'))
    big = np.concatenate([np.pad(np.kron(r, np.ones((8, 8, 1), 'uint8')), ((0, 0), (0, 8), (0, 0))) for r in ims], 1)
    Image.fromarray(big).save(out + 'look.png')
    one = np.concatenate([np.pad(r, ((0, 0), (0, 4), (0, 0))) for r in ims], 1)
    Image.fromarray(np.kron(one, np.ones((2, 2, 1), 'uint8'))).save(out + 'look2.png')
    print('luma', [round(float((r.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1) for r in ims])


def picture(art, f):
    T = room(art)
    lamp(T, art)
    L = layout(art)
    st = story(f, L)
    F = Fine()
    torso_w(T, F, L, st)
    far_arms(F, L, st)
    torso_side(T, F, L, 'd')
    torso_side(T, F, L, 'r')
    F.lay(T)
    for w in 'wdr':
        head(T, w, *L['head_' + w])
    F = Fine()
    bowl(T, F, *L['bowl'])
    F = Fine()
    plate(T, F, *L['plate'])
    mug(T, *L['mug_w'], TERRA)
    if L['mug_d']:
        mug(T, *L['mug_d'], BOWL)
    for (x, y), thick in st['piles']:
        face_down(T, x, y, thick)
    for (x, y), rank, suit in st['ups']:
        face_up(T, x, y, rank, suit)
    for x, y, rank in st['spread']:
        face_up(T, x, y, rank)
    for x, y in st['fly']:
        face_down(T, x, y, air=True)
    arms(T, L, st)
    return T


def frame_image(art, f):
    im = np.zeros((N, N, 3))
    picture(art, f).lay(im)
    return np.clip(im, 0, 255).round()


def paint_version(v):
    frames = []
    for f in range(FRAMES):
        im = frame_image(v.art, f)
        frames.append({(x, y): hexc(tuple(int(c) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'cards')


def ground():
    """The face's wall behind the clock and date, as stops of (row, colour), for the check of the text."""
    im = frame_image(False, 0)
    return [(y, hexc(tuple(int(c) for c in im[y, 31]))) for y in range(4, 26)]


if __name__ == '__main__':
    if '--look' in sys.argv:
        look([int(a) for a in sys.argv[sys.argv.index('--look') + 1:]] or [0], os.path.expanduser('~/.cache/pixoo-designs/game-night/'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'wall': ground()})
    pk.finish(problems, code)
