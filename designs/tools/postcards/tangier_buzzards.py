"""tangier-buzzards: three people on a hill near Tangier count honey buzzards on their fingers until one bird turns round, for the Morocco series, held for 13 May 2029, on a 64x64 LED panel.

The picture. Hazy midday over the Strait of Gibraltar. A wide, slanting wheel of small birds turns slowly in the high blue, its middle empty; a thread of them leaves it on the right and goes down over the water, smaller and smaller, to a low blue-grey coast, Spain. One or two birds are close: long wings with dark tips, a small head, a longish tail; one of the pale kind, one of the dark. In front, on a green hill with yellow flowers, stand a woman with a grey bob, a green jacket and small field glasses, a teenager in an orange hoodie and a tall dark-brown man with a yellow cap and a cream shirt. One small white ship lies far out.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). In the art every two poses a bird leaves. The teenager counts them on one hand, held at the chin: one finger, two, a whole hand. The hand is full; the teenager and the man look at each other, and he goes on with his: one, two, a whole hand. Then the woman with hers. In the middle of this one bird turns round over the water and comes back to the left, beating its wings, against the thread's direction. When it takes its place in the wheel again nobody knows what they have: they look at each other and all three hands close.

How the loop closes. The teenager starts again from one. The birds never start again: each follows one path that is worked out from its place in the line and the poses since it joined, sixteen places a loop. It comes out of the haze on the right just behind the spot where the others leave, goes round once and slides off, so the wheel is always full and never doubled. The bird that comes back takes one of those free places.

The wheel. The near side is low in the picture and large, the far side high, small and hazy; all go one way: to the right along the far side, down toward us, back to the left along the near side, up and away. In the art they fly in two rings, one six rows outside the other. No two clear birds come nearer than two clear pixels in any pose, and the bird that beats its way back has at least three round it; the numbers in the plan below were found by trying many and counting. Behind the far side of the art are a few hints of birds, one or two pixels each.

The face. The light text pair stands on the high blue. The wheel is flat and lies between row 28 and row 39, with every second bird of the art and one place left empty for the bird that comes back; above it and below it the sky stays free. One close bird at a time has the strip beside the text, first climbing on the left, then coming down on the right. People, hill, water and coast are the same on both versions.

Facts, from pages read or, for the shape of the bird and the width of the strait, partly from search results that quote them. MaghrebOrnitho: 3730 honey buzzards were counted at Jbel Moussa on 5 May 2016, on a day with more than six thousand birds of prey, and 280 two days later in bad weather. Sounding Wild: honey buzzards peak there in the first half of May; people watch from the ridge, from the bay below it and from Cap Spartel west of Tangier, best from two hours after sunrise, when thermals build. Gibraltar Ornithological and Natural History Society, May 2025: 2948 honey buzzards on 9 May, 2965 on 10 May, 3 on 13 May. Wikipedia, European honey buzzard: 1.30 to 1.50 m across the wings, 52 to 60 cm long, soaring on flat wings with the tips sometimes drooped, a small head on a long neck, a tail longer than a buzzard's with a broad dark bar near its end. Oiseaux.net: the tail is at least as long as the wing is broad. BirdForum Opus and eBird: from very pale to very dark. Wikipedia, Mirador del Estrecho, and other pages: the strait is some 13 to 14 km wide at its narrowest; from Tangier the south tip of Spain is 27 km away (European Space Agency), and on a clear day its coast is seen from the town.

Sizes, at 11 px to the metre where the people stand. The man is 20 px, the woman 19 and the teenager 18, more than the 11 to 15 planned: with smaller hands the fingers could not be counted. An open hand is 5 px wide and 4 high, about one and a half times life size, drawn as three fingers and a thumb for want of room. A honey buzzard beside them would be 14 to 16 px across; the one overhead is that size, the close ones are 9 to 11 and the small ones 3 to 5, so they are farther off. The coast is 3 to 4 px high, a few times too high.

Where it departs from them. No page read gave the height at which these birds leave the African side. In life a bird is lost to the eye long before the far coast; here the thread can be followed all the way. The place is any green hill on that shore, not a known watch point.
 On the face the thread has half as many birds as the fingers count."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tangier-buzzards'
FRAMES, SPEED = 48, 200
META = {"title": "Halfway to Europe", "category": "nature",
        "description": "A green hill near Tangier in May. Honey buzzards ride the warm air round and round, then slide off one behind another over the blue strait toward Spain. Three people count on their fingers: one, two, a whole hand, then the neighbour's hand, then the next one's. All hands are full when one bird turns round and comes back. Start again from one. "
                       "#morocco #birds #migration #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_barleygreen': pk.make_ramp(['#12343A', '#265C46', '#528C50', '#94BC60', '#D2DE92', '#F8F8D4']),
    'ma_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_oilskin': pk.make_ramp(['#5A1C14', '#A63C10', '#E86818', '#FC9A44', '#FFCE92', '#FFF4E2']),
    'ma_vatsaffron': pk.make_ramp(['#5C3408', '#A06808', '#DCA010', '#F8CC3C', '#FFE88C', '#FFFCE0']),
    'ma_straithaze': pk.make_ramp(['#34587C', '#5A82A4', '#90B0C4', '#C0D4D8', '#E6EEE8', '#FDFDF6']),
    'ma_straitblue': pk.make_ramp(['#0C2E5E', '#185488', '#3482B2', '#74B2CC', '#BCDEE0', '#F4FCF4']),
    'ma_buzzard': pk.make_ramp(['#1E1618', '#443230', '#745846', '#A88A68', '#DAC49C', '#FAF0D8']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('ma_straithaze', 'ma_straitblue',)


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



# ---- the plan: rows of the horizon, and the wheel of birds, seen from the side and a little from below: middle, half width, half height, rows between its two rings
HORIZON = 45
WHEEL = {False: (25, 33.9, 21.5, 5.4, 0), True: (25, 19.0, 21.5, 8.0, 6)}
TURN, EVERY, NEARER = {False: 58, True: 39}, 2, .1                             # poses for one round; poses between two birds (on the face every second one is there); how much longer the steps are on the near side
OUT, IN = {False: 402, True: 399}, 60                                          # degrees clockwise from the far side's middle: where a bird leaves after its round, where the next one comes out of the haze
THREAD = {False: ((49, 27.0), (61, 30.0), (59.5, 38.0)), True: ((53, 13.0), (63, 23.0), (61.0, 38.0))}   # the line of birds that leaves, bent toward the far coast
AWAY, ROUND_AT = {False: 16, True: 14}, {False: 12, True: 13}                  # poses from the wheel to the coast; poses until one of them turns round
BACK, HOME, SEEN = 8, {False: 6, True: 8}, {False: 51, True: 53}               # the place in the wheel that the returning bird takes, its poses on the way there, the column where we first see its wings
FLAP = ('wing up', 'wing out', 'wing down', 'wing out')
DARK, LOW = 0, {False: 0, True: 9.0}                                           # a dark bird that comes by close; how far below the wheel a close bird flies
LEFT_OUT = {False: (6,), True: ()}                                             # a place in the wheel that stays empty: room for the bird that comes back
OVER = 46, 1.0, 5                                                              # the bird right over us in the art: its first column, its steps to the right, its row


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- land, sky and water
def light(c):
    """L* of colours."""
    c = np.asarray(c, float) / 255
    y = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]
    return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)


# column: rows above the horizon
COAST = {24: 0, 33: 1, 42: 2, 49: 3, 55: 3, 60: 2, 67: 1}


def land(T, art):
    H = HORIZON
    if art:
        sky = np.interp(YY, (0, 14, 28, 36, H), (.7, 1.4, 2.5, 3.6, 5.2))
    else:
        sky = np.interp(YY, (0, 12, 25, 34, 40, H), (0, .4, 1.2, 2.5, 3.6, 5.0))
    T.put(YY < H, 'ma_straitblue', sky)
    T.put((YY >= H - 3) & (YY < H), 'ma_straithaze', np.interp(YY, (H - 3, H), (3.6, 4.6)))
    top = H - np.round(np.interp(XX, list(COAST), list(COAST.values())))
    T.put((YY >= top) & (YY < H), 'ma_straithaze', 1.4 + .5 * (YY - top) / 3)
    T.put(YY >= H, 'ma_straitblue', np.interp(YY, (H, H + 3, 64), (5.6, 4.6, 3.6)))
    for y, x, w, s in ((H + 1, 30, 9, 6.8), (H + 2, 47, 11, 6.6), (H + 4, 16, 6, 5.8), (H + 5, 33, 5, 5.8), (H + 6, 54, 8, 5.8), (H + 9, 50, 5, 5.0), (H + 11, 58, 6, 5.0)):
        T.put((YY == y) & (XX >= x) & (XX < x + w), 'ma_straitblue', s)
    T.sprite(['..ww...', '.wwwe..', 'eeeeeee'], 54, H + 3, {'w': ('ma_cloth_white', 8), 'e': ('ma_denim', 2.6)})                       # one small ship
    crest = 57 + np.round(np.interp(XX, (0, 12, 30, 48, 63), (-1, 0, 1, 3, 6)) + .8 * (vn(XX, 0 * XX, 4, 2) - .5))
    g = 4.6 + 1.6 * (vn(XX, YY * 1.6, 5, 7) - .5) - .25 * (YY - crest)
    T.put(YY >= crest, 'ma_barleygreen', g)
    T.put(YY == crest, 'ma_barleygreen', 6.2)
    for x, y in ((3, 62), (14, 60), (16, 61), (30, 62), (32, 61), (48, 63), (53, 62), (55, 63)):
        T.dot(x, y, 'ma_vatsaffron', 6)


# ---- the birds. The wheel turns one way: over to the right along its far side, high and small; toward us on the right; back to the left along its near side, low and large; away on the left
GULL = {5: ['b...b', '.ccc.'], 4: ['b..b', '.cc.'], 3: ['b.b', '.c.'], 2: ['cc'], 1: ['c'], 'right': ['bb..', '..cb'], 'left': ['..bb', 'bc..']}
#       honey buzzards by hand, from below: long wings with dark tips, a small head, a longish tail; k dark tip, b brown, p pale, h head, t tail; the row of the body
HAWK = {'level': (['k.........k', 'kbb..h..bbk', '.bppbpbppb.', '...ppppp...', '.....p.....', '....tpt....'], 2),
        'tilt': (['.........kk', '.....h.bbb.', '...bbpppb..', '.bppppp....', 'kbp..p.....', 'k...tt.....'], 2),
        'large level': (['..............kk', 'k...........bbk.', 'kkb....h..bpbk..', '.kbpb.bhbbppb...', '..bppppppppb....', '...bpppppp......', '......ppp.......', '......bpp.......', '......tkt.......'], 3),
        'large tilt': (['............k.k', '............bkk', '.......h...bpb.', '.......bb.bpb..', '....bbppppppb..', '..bbppppppb....', '.bpppb.pp......', 'kbbb...pp......', 'kk.....tkt.....', '.k.............'], 4),
        'wing up': (['...k...kk', '...bb.bbk', '....bbbb.', 'hbppppbtt', '..ppp....'], 3),
        'wing out': (['.....kk..', '....bbb..', 'hbppppbtt', '...pbbb..', '.....bbkk'], 2),
        'wing down': (['hbppppbtt', '..pbbbb..', '....bbb..', '.....bkk.'], 0)}
COATS = {0: {'k': 2.4, 'b': 6.2, 'p': 8.2, 't': 6.4, 'h': 5.0, 'c': 8.2}, 1: {'k': 1.4, 'b': 6.2, 'p': 3.4, 't': 6.0, 'h': 4.4, 'c': 8.2}}


def ring(art, deg, lane=0.0):
    """The place on the wheel, deg degrees clockwise from the middle of its far side, `lane` pixels outside its middle line."""
    x, y, a, b, _ = WHEEL[art]
    return x + (a + lane) * np.sin(np.radians(deg)), y - (b + lane) * np.cos(np.radians(deg))


def turned(art, age):
    """How far round a bird is `age` poses after it joined: even steps along the curve, longer ones on the near side."""
    deg = np.arange(0, 721)
    x, y = ring(art, deg)
    way = np.append(0, np.cumsum(np.hypot(np.diff(x), np.diff(y)) / (1 - NEARER * np.cos(np.radians(deg[1:])))))
    return float(np.interp(way[IN] + age / TURN[art] * way[360], way, deg))


def stay(art):
    """Poses from joining to leaving."""
    return next(a for a in range(99) if turned(art, a) >= OUT[art])


def line(art, t, lane):
    """The line that leaves the wheel, t from 0 to 1."""
    p = np.array([ring(art, turned(art, stay(art)), lane), *THREAD[art]])
    return tuple((1 - t) ** 3 * p[0] + 3 * t * (1 - t) ** 2 * p[1] + 3 * t * t * (1 - t) * p[2] + t ** 3 * p[3])


def close_by(art, deg):
    """How far outside the wheel's middle line a bird flies that comes close to us."""
    return LOW[art] * float(np.clip(-2 * np.cos(np.radians(deg)), 0, 1))


def flight(n, age, art):
    """Where bird n (of sixteen) is `age` poses after its place in the wheel came free: x, y, drawing, how clear (0 a hint, 1 haze, 2 clear, 3 clear and of the dark kind); None when it is not in the picture."""
    if n in LEFT_OUT[art] or age < 2 and n == (DARK if art else BACK + 2):       # the second: a first hint that would come too near a clear bird
        return None
    lane, last = WHEEL[art][4] * (n % 2 - .5), stay(art)
    if age > last:                                                             # on the line toward the coast; one of them turns round there
        t = (age - last) / AWAY[art]
        if t > 1 or age >= last + ROUND_AT[art] and (last + ROUND_AT[art] + 2 * n) % BEATS == 2 * BACK:
            return None
        return *line(art, t, lane), 4 if t < .3 else 3 if t < .9 else 2, 2 if t < .8 else 1
    deg = turned(art, age)
    near = -np.cos(np.radians(deg))
    if n == BACK or n == DARK and art:                                         # these two come by close to us
        if n == BACK and age < HOME[art]:                                      # it turns, a small one still, and beats its way back
            a, end = line(art, ROUND_AT[art] / AWAY[art], 0), turned(art, HOME[art])
            c, q = ring(art, end, close_by(art, end)), max(0, age - 1) / (HOME[art] - 1)
            if age < 2:
                return a[0] - 2 * age, a[1] + age, (4, 'left')[age], 2
            return SEEN[art] + (c[0] - SEEN[art]) * q, min(36, a[1] + (c[1] - a[1]) * q ** .6), FLAP[age % 4], 2
        lane = close_by(art, deg)
        if near > .5 and art:
            return *ring(art, deg, lane), 'tilt' if deg < 165 else 'level' if deg < 200 else '-tilt', 2 + (n == DARK)
    size = (5 if art else 4) if near > .45 else 3 if near < 0 and abs(np.sin(np.radians(deg))) < .8 else 'right' if deg < 180 else 'left' if deg < 300 else 4
    return *ring(art, deg, lane), 2 if age < 2 else size, 0 if age < 2 else 2 if near > .1 else 1


def large(art, s):
    """The bird right over us, one at a time: x, y, drawing, coat."""
    if art:                                                                    # down into the upper right corner and out over the sea, while the teenager counts
        k = (s - 28) % BEATS
        return (OVER[0] + OVER[1] * k, OVER[2] - .16 * max(0, 7 - k) ** 2, '-large tilt' if k < 7 else 'large level' if k < 12 else 'large tilt', 0) if k < 24 else None
    k = (s - 22) % BEATS                                                       # up on the left of the text, then down on its right
    if k < 16:
        return min(4, -6 + 3 * k), 25 - 2.0 * k, '-tilt', 0
    return 60 + 3 * max(0, k - 28), -4 + 2.0 * (k - 16), 'tilt', 1


def pixels(x, y, name):
    """The pixels of one bird: {(column, row): letter}."""
    flip = str(name)[0] == '-'
    rows, body = (GULL[name], int(name in (3, 4, 5))) if name in GULL else HAWK[name.lstrip('-')]
    x0, y0 = int(np.floor(x - len(rows[0]) / 2 + .5)), int(np.floor(y + .5)) - body
    return {(x0 + i, y0 + j): ch for j, row in enumerate(rows) for i, ch in enumerate(row[::-1] if flip else row) if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N}


STEPS = np.arange(0, 10.01, .25)
HAZY = 'ma_straithaze'
LADDER = light(colours(HAZY, STEPS))


def crowd(s):
    """The far ones, a hint each, behind the wheel in the art: [(x, y, how wide)]."""
    out = []
    for i in range(24):
        deg, j = (i + s * 4 / BEATS) * 15, _hash(i % 4, 5, 2)                  # they move on by four places a loop
        if not 45 < deg % 360 < 275:
            out.append((*ring(True, deg, 6 + 4 * j), 1 + i % 2))
    return out


def birds(T, art, s):
    """All birds at pose s, the far ones first."""
    sky = light(colours('ma_straitblue', np.where(T.name == T.index('ma_straitblue'), T.step, 5)))

    def hazy(x, y, over):
        T.dot(x, y, HAZY, np.interp(sky[y, x] + over, LADDER, STEPS))

    small = [f for age in range(stay(art) + AWAY[art] + 1) if (s - age) % (EVERY if art else 2 * EVERY) == 0 for f in [flight((s - age) // EVERY % 16, age, art)] if f]
    for f in crowd(s) if art else ():
        for i, j in pixels(*f):
            hazy(i, j, 9)
    for x, y, name, clear in small:
        for (i, j), ch in pixels(x, y, name).items():
            if clear < 2:
                hazy(i, j, (8, 19)[clear])
            else:
                T.dot(i, j, 'ma_buzzard', COATS[clear - 2][ch])
    for f in (large(art, s),):
        for (i, j), ch in pixels(*f[:3]).items() if f else ():
            T.dot(i, j, 'ma_buzzard', COATS[f[3]][ch])


# ---- the three who count, each drawn facing right
SKIN = {'her': ('ma_skinwheat', 5.8), 'kid': ('ma_skinolive', 5.4), 'him': ('ma_skincoffee', 4.8)}
CLOTH = {'her': ('ma_cloth_green', 4.0), 'kid': ('ma_oilskin', 4.4), 'him': ('ma_cloth_white', 7.0)}
LEGS = {'her': ('ma_denim', 3.0), 'kid': ('ma_donkeygrey', 3.0), 'him': ('ma_denim', 1.6)}
BONE = {'her': 3.0, 'kid': 3.0, 'him': 3.3}
SIZE = {'her': (6, 6), 'kid': (6, 5), 'him': (7, 6)}                          # rows of trunk, rows of leg
HEAD = {('her', 'up'): ['..gggg.', 'gggggs.', 'gggses.', 'gggssss', 'gggsms.', 'gggsss.', '.gsss..'],
        ('her', 'on'): ['..ggg..', '.ggggg.', 'gggsss.', 'gggses.', 'gggssss', 'gggsms.', 'gggsss.'],
        ('kid', 'up'): ['..hhhh.', 'hhHhss.', 'hhhses.', '.hhssss', '.hssms.', '..ssss.', '..sss..'],
        ('kid', 'on'): ['.hhhhh.', 'hhHhhh.', 'hhhsss.', 'hhhses.', '.hsssss', '.hssms.', '..ssss.'],
        ('him', 'up'): ['...yyy..', '..yyyyvv', '.hhhsss.', '.hhsess.', '.hhsssss', '..hsmms.', '..sssss.'],
        ('him', 'on'): ['...yyy..', '..yyyyvv', '.hhhsss.', '.hhsess.', '.hhsssss', '..hsmms.', '..sssss.']}
HAND = {0: ['.ss', 'sss'], 1: ['.s..', '.s..', '.sss', 'ssss'], 2: ['.s.s', '.s.s', '.sss', 'ssss'], 5: ['s.s.s', 's.s.s', '.sss.', 'ssss.']}


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def person(T, who, x, foot, look, hand, back=False):
    """One watcher. x: the middle column; foot: the row of the shoes; hand: the number of fingers up, or 'pocket', or 'glass' (on her field glasses); back: the head turned round to the neighbour."""
    trunk, legs = SIZE[who]
    J, C, S = LEGS[who], CLOTH[who], SKIN[who]
    hip = foot - legs
    top = hip - trunk + 1
    for q, d in ((-2, -.8), (1, 0)):
        T.put((XX >= x + q) & (XX <= x + q + 1) & (YY > hip) & (YY < foot), J[0], J[1] + d)
        T.put((XX >= x + q) & (XX <= x + q + 1 + (d == 0)) & (YY == foot), 'ma_hair', 1.4 + d)
    for y in range(top, hip + 1):
        a, b = x - 2 - (y > top), x + 2 + (y > top) * (y < hip)
        T.put((YY == y) & (XX >= a) & (XX <= b), C[0], C[1] - .5 * (y == hip))
        T.put((YY == y) & (XX >= a) & (XX <= a + 1), C[0], C[1] - 1.0)
    rows = HEAD[who, look]
    ink = {'g': ('ma_donkeygrey', 6.6), 'h': ('ma_hair', .9), 'H': ('ma_hair', 2.6), 's': S, 'm': (S[0], S[1] - 1.0), 'e': ('ma_hair', 0), 'y': ('ma_vatsaffron', 5.0), 'v': ('ma_vatsaffron', 3.4)}
    T.sprite(rows, x - 3 - (back and len(rows[0]) == 8), top - 1, ink, flip=back)
    b = BONE[who]
    a = (x + .3, top + 1.2)
    c = (a[0] - 1.0, a[1] + 1.5 * b) if hand == 'pocket' else (a[0] + 1.1 * b, a[1] + .5 * b) if hand == 'glass' else (a[0] + 1.66 * b, a[1] - .25 * b)
    e = joint(a, c, 1, b)
    limb = along(a, e, .8) | along(e, c, .95)
    near = (along(a, e, 1.7) | along(e, c, 1.7)) & (T.name == T.index(C[0])) & (XX <= x + 3)
    T.put(near, C[0], C[1] - 1.1)
    T.put(limb, C[0], C[1] + .9)
    u, v = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    if who == 'her':                                                          # small field glasses on her chest; until she counts her hand is on them
        T.sprite(['oo', 'oO'], x + 2, top + 3, {'o': ('ma_hair', 1), 'O': ('ma_donkeygrey', 4)})
    if hand == 'pocket':
        T.sprite(['ww'], u, v + 1, {'w': (C[0], C[1] - 1.8)})
    elif hand == 'glass':
        T.sprite(['ss', 'ss'], u, v + 1, {'s': S})
    else:
        T.sprite(HAND[hand], u, v, {'s': S})


# ---- what happens, by the story's own count of poses; the film starts at START
START = 12
#         first pose: fingers up, or where the hand rests; where they look
KID = {0: 1, 3: 2, 6: 5, 27: 0}
HIM = {0: 'pocket', 8: 0, 9: 1, 11: 2, 14: 5, 28: 0, 29: 'pocket'}
HER = {0: 'glass', 16: 0, 17: 1, 18: 2, 20: 5, 29: 0, 30: 'glass'}
LOOK = {'her': {0: 'up', 25: 'on', 31: 'up'}, 'kid': {0: 'up', 7: 'on', 9: 'up', 26: 'on', 31: 'up'}, 'him': {0: 'up', 7: 'on', 9: 'up', 25: 'on', 30: 'up'}}
ROUND = {0: False, 7: True, 9: False, 25: True, 30: False}                     # the tall man turns his head to the teenager


def scene(p, art):
    s = (p + START) % BEATS
    T = Tones()
    land(T, art)
    birds(T, art, s)
    person(T, 'her', 7, 61, at_pose(LOOK['her'], s), at_pose(HER, s))
    person(T, 'kid', 23, 61, at_pose(LOOK['kid'], s), at_pose(KID, s))
    person(T, 'him', 40, 62, at_pose(LOOK['him'], s), at_pose(HIM, s), at_pose(ROUND, s))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'halfway to europe')


if __name__ == '__main__':
    walls = {'the high blue': [(y, pk.shade('ma_straitblue', s)) for y, s in ((0, 0), (12, .4), (25, 1.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
