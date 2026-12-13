"""chai-latte: a big round mug of speckled cream stoneware on a thick knitted mat in marigold and rust, on a rainy
autumn afternoon. The chai is a warm tan under a thick cap of foam dusted with cinnamon. Behind it is a rain-dark
window in plum and slate, with soft lights out of focus; amber lamplight comes from the front, at the left. Round the
mug lie two cinnamon sticks tied with red thread, a star anise, three cardamom pods, a curl of orange peel and a small
brass spoon, and a ball of teal wool rests on the table behind the mat.

The story, once a loop (48 frames; the steam and the rain move on every frame, all else on even ones, so p is one of
24 poses of 0.4 s):
  p 0-1    quiet: the full mug steams, drops run down the glass
  p 2-5    a hand in a mustard jumper, its sleeve pulled over the palm, drops a star anise on the foam
  p 4-9    the star bobs and turns, and the foam closes round it; the ball of wool rolls a little by itself
  p 7-12   a small tabby's head comes up behind the table: it looks at the wool, the mug and the steam, and sniffs
  p 13-17  it sneezes a puff of cinnamon off the foam, gets a brown nose, looks about, and sinks out of sight
  p 17-19  the hand takes the brass spoon and lifts the star out
  p 20-23  it comes back with a small sieve and dusts new cinnamon over the foam

The face has the mug below the date, and its steam goes up the panel's right edge. The art version's mug is half as
tall again, and its steam curls up the window."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coffee_kit as ck  # noqa: E402
from coffee_kit import C, rgb, hexc, noise  # noqa: E402

SLUG = 'chai-latte'
N, POSES = 48, 24
META = {"title": "Chai Latte", "category": "everyday",
        "description": "A cinnamon-dusted chai latte steams on a knitted mat by a rainy window, and a small tabby "
                       "comes up to sniff it. #chai #cozy #pixelart"}


def col(h):
    return np.array(rgb(h), float)


def cols(*hs):
    return [col(h) for h in hs]


# ---- colours, shadow to full light

STONE = cols('#3A2233', '#5C3A44', '#86594F', '#B08062', '#D2A67C', '#EAC89A', '#F8E0B8', '#FFF1D4', '#FFFAEA')
CLAY = cols('#34191F', '#532722', '#7A3B28', '#A35832', '#C67C46', '#E0A066')
FOAM = cols('#A8744E', '#C8966A', '#DFB588', '#EFD0A6', '#F9E4C2', '#FFF2DA', '#FFFBF0')
SPICE = cols('#6E3216', '#8E451C', '#AC5C28', '#C67A3E')
CHAI = cols('#8C5228', '#B67440', '#D09256')
GOLD = cols('#5A2A12', '#8E4A12', '#C47414', '#E89A22', '#F9BC40', '#FFD874')
RUST = cols('#3E1216', '#68201A', '#963420', '#BE4C28', '#DC6C38', '#F09458')
OAT = cols('#5A3A34', '#8E6450', '#C0946E', '#E2BE90', '#F6DEB4', '#FFF0D2')
WOOD = cols('#1C0E18', '#2E161C', '#462220', '#643426', '#884C2E', '#AE6C3A')
WOOL = cols('#0E2A3A', '#16444E', '#1F6464', '#33887E', '#58AE9A', '#92D2B8')
MUSTARD = cols('#5C3410', '#8C5412', '#BC7C18', '#DE9F2A', '#F3C24E', '#FFE08A')
SKIN = cols('#54281E', '#7E4230', '#A86446', '#C98660', '#E4A97E')
BARK = cols('#34140E', '#5A2614', '#84401E', '#AC602C', '#D08A48', '#ECB470')
POD = cols('#26401C', '#44682A', '#6C9440', '#9CBE62')
PEEL = cols('#A8400E', '#DE6A14', '#F8922A', '#FFB858', '#FFE6B4')
BRASS = cols('#4E3010', '#8A5A18', '#C48C2C', '#EABC50', '#FFE698')
STEAM = col('#F2DED6')
DROP = cols('#2E2A48', '#6C6C94', '#A6A8C6', '#E2DCE6')


def step(ramp, s):
    return ramp[max(0, min(len(ramp) - 1, int(math.floor(s + .5))))]


def mixc(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def bump(x, mid, width):
    return math.exp(-((x - mid) / width) ** 2)


def dot(im, x, y, c):
    x, y = int(math.floor(x + .5)), int(math.floor(y + .5))
    if 0 <= x < 64 and 0 <= y < 64:
        im[y, x] = c


def sprite(im, rows, pal, x0, y0):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in pal:
                dot(im, x0 + i, y0 + j, pal[ch])


def rod(im, a, b, r0, r1, shade):
    """A round-ended bar from a to b, r0 to r1 thick: shade(t in px along it, s across from -1 to 1) gives a colour.
    s is negative on the side that faces up or left."""
    (x0, y0), (x1, y1) = a, b
    length = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    nx, ny = -uy, ux
    if ny < 0 or (ny == 0 and nx < 0):
        nx, ny = -nx, -ny
    for y in range(64):
        for x in range(64):
            t = (x - x0) * ux + (y - y0) * uy
            q = max(0, min(length, t))
            r = r0 + (r1 - r0) * q / length
            if math.hypot(x - x0 - ux * q, y - y0 - uy * q) <= r:
                c = shade(t, ((x - x0) * nx + (y - y0) * ny) / r)
                if c is not None:
                    im[y, x] = c


# ---- where things stand

class Plan:
    def __init__(self, art):
        self.art = art
        # the mug: middle, half-width, the rim's middle row and half-height, foot
        self.cx, self.r, self.rim, self.ry, self.foot = (35, 18, 25, 5.0, 53) if art else (36, 14, 36, 4.0, 52)
        self.puff = 5.0 if art else 3.4                    # how high the foam stands over the rim
        self.ball = (6, 48)
        self.cat = (7, 30)

    def half(self, y):
        """The mug's half-width at row y (measured on its middle line)."""
        t = (y - self.rim) / (self.foot - self.rim)
        pts = ((0, .83), (.15, .90), (.35, .98), (.52, 1), (.68, .96), (.82, .86), (.93, .71), (1, .56))
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if t <= b:
                return self.r * (u + (v - u) * max(0, t - a) / (b - a))
        return self.r * .56

    def mouth(self, x, y):
        """Under 1 inside the mug's mouth."""
        return math.hypot((x - self.cx) / (self.half(self.rim) - 1.0), (y - self.rim) / (self.ry - .9))


PLANS = {art: Plan(art) for art in (False, True)}
RAIL, TABLE = 42, 46


# ---- the window: rain-dark, out of focus

GLASS = ((0, '#1C162E'), (22, '#241C3A'), (34, '#332848'), (46, '#463350'))
# soft lights: x, y, radius, colour, strength. The art version has those of both lists.
LIGHTS = ((14, 33, 4.6, '#F09A3C', .7), (3, 25, 4.0, '#B4505A', .5), (21, 38, 3.4, '#FFC45C', .62), (9, 39, 3.0, '#C8646C', .5),
          (59, 35, 4.6, '#F4A844', .68), (54, 40, 3.2, '#C05C5C', .5), (61, 24, 3.4, '#5E7896', .5), (60, 8, 3.8, '#8C4A62', .42),
          (3, 9, 3.6, '#566C8C', .38), (28, 34, 3.6, '#6C7CA0', .36))
HIGH = ((13, 16, 5.2, '#E88E3C', .58), (24, 8, 4.0, '#8A4A66', .5), (50, 15, 5.0, '#F09C3E', .58), (40, 6, 4.2, '#56709A', .45),
        (8, 24, 3.2, '#F6B650', .55), (56, 25, 3.6, '#B85860', .5))
BEADS = ((58, 14), (3, 16), (7, 29), (17, 30), (61, 30), (57, 4), (6, 4), (55, 33), (12, 37))
HIGH_BEADS = ((17, 6), (28, 14), (45, 4), (52, 8), (34, 4), (20, 22), (47, 20), (10, 10), (38, 12))


def window(art):
    a = np.zeros((64, 64, 3))
    for y in range(64):
        for (y0, c0), (y1, c1) in zip(GLASS, GLASS[1:]):
            if y0 <= y <= y1:
                a[y, :] = mixc(col(c0), col(c1), (y - y0) / (y1 - y0))
    yy, xx = np.mgrid[0:64, 0:64]
    for x, y, r, c, s in LIGHTS + (HIGH if art else ()):
        d = np.hypot(xx - x, yy - y)
        disc = np.clip((r + .8 - d) / 1.6, 0, 1) * (.78 + .22 * np.clip(d / r, 0, 1) ** 3)     # a lens's disc: its edge a little brighter
        halo = .30 * np.clip(1 - d / (r * 2.3), 0, 1) ** 1.5
        a += (col(c) - a) * (np.maximum(disc, halo) * s)[..., None]
    a = np.round(a / 4) * 4
    for x, y in BEADS + (HIGH_BEADS if art else ()):       # drops that stay
        a[y, x] = mixc(a[y, x], DROP[2], .55)
        a[y + 1, x] = mixc(a[y + 1, x], DROP[1], .55)
    return a


# the drops that run: column, first and last row, the frame it starts at, rows a frame, where it steps aside
RUNS = ((57, 2, 34, 3, 1, 17), (61, 6, 40, 27, 1, 21), (5, 1, 33, 14, 1, 12), (15, 28, 41, 36, 1, 36), (8, 12, 40, 33, 1, 30))
HIGH_RUNS = ((24, 1, 24, 8, 1, 13), (47, 2, 17, 25, 1, 9), (12, 2, 40, 20, 1, 22), (38, 0, 15, 40, 1, 6))


DRY = {False: set(), True: set()}      # where a drop would blink against the steam in front of it


def rain(im, art, k):
    """Drops running down outside: each head lights a pixel once, and its track fades behind it."""
    for x, y0, y1, start, v, bend in RUNS[:3 if art else 5] + (HIGH_RUNS if art else ()):
        age = (k - start) % N
        for y in range(y0, y1 + 1):
            since = age - (y - y0) / v
            if since < 0 or y < 0:
                continue
            s = .9 if since < 2 else .50 * (1 - (since - 2) / 12)
            s *= min(1, (y1 - y + 2) / 6)
            if s > .04 and y < RAIL:
                xx = x + (1 if y > bend else 0)
                if (xx, y) in DRY[art]:
                    continue
                im[y, xx] = mixc(im[y, xx], DROP[3] if since < 1 else DROP[2], round(s * 8) / 8 * .75)


# ---- the table and the knitted mat

def table(im):
    for y in range(RAIL, 64):
        for x in range(64):
            warm = 1.3 * bump(x, 6, 26)
            if y < TABLE:
                s = (3.4, 2.0, .2, 0)[y - RAIL] + (warm * .8 if y < RAIL + 2 else .2)
            elif y == TABLE:
                s = 3.2 + warm
            else:
                s = 1.7 + warm + (.5 if noise(x // 9, y // 2, 4) > .6 else 0) - .5 * (y == TABLE + 4 or y == 58)
            im[y, x] = step(WOOD, s)


MAT = (47, 61)
BANDS = (GOLD, GOLD, RUST, OAT, RUST, GOLD, GOLD)


def mat_side(y):
    """The mat's left and right ends at row y."""
    g = (y - MAT[0]) / (MAT[1] - MAT[0])
    wave = .6 * math.sin(y * 1.6)
    return 15 - 8 * g + wave, 53 + 9 * min(1, g * 1.5) - wave


def mat(im, plan):
    """Thick knitting: plump stitches in upright columns of V, six pixels wide, in marigold, oat and rust."""
    y0, y1 = MAT
    for y in range(y0 - 1, 64):
        a, b = mat_side(min(y, y1))
        for x in range(64):
            if not a <= x <= b:
                if y > y0 and a - 2 <= x <= b + 2:         # its shadow on the wood
                    im[y, x] = step(WOOD, .6)
                continue
            u = (x - 35.5) / (1 + .02 * (y - 56)) + 143.5
            f = u % 7
            off = abs(f - 3.5)                               # 0 at the V's point, 3 at the column's edge
            v = y - y0 + 10.4 - (3.4 - off) * .95
            row, g = int(v // 4.2), (v % 4.2) / 4.2
            ramp = BANDS[(row - 2) % len(BANDS)]
            s = 3.9 - 1.5 * (g > .76) - .7 * (.76 >= g > .52) + .6 * (.1 < g < .34) - .8 * (off > 3)
            s += .7 * bump(x, 8, 26) - .3 + (.35 if f < 3.5 else -.15)
            if y == y0 - 1:
                s += .4
            s -= 1.7 * bump(x, plan.cx + 9, plan.r * .95) * (1 if y < plan.foot + 4 and x > plan.cx - plan.r * .7 else 0)     # the mug's shadow
            if y > y1:
                s -= 1.8 if y == y1 + 1 else 3
            im[y, x] = step(ramp, s)


# ---- the things on the table

# a star anise, eight plump uneven pods: turned two ways, in the art version's size and the face's. a tip, b body,
# s a shiny seed, h the heart
STAR = ((('......aa.......', '..aa..bb..aaa..', '..abb.sb.bba...', '...bbbbbbbb....', 'aabb.bhhb.bbsaa',
          'abbsbbhhbbbbbba', '....bbbbbb.....', '..bsb.bb.bbb...', '.aab..bb..bbaa.', '......aa.......'),
         ('...aa....aa....', '...abb..bba....', 'aa..bb..bs..aa.', 'abbb.bbbb.bbbaa', '..bbbbhhbbbb...',
          '..sbbbhhbbbs...', 'aabb.bbbb.bbbba', 'aa..bb..bb...aa', '...bbb..bbb....', '...aa....aa....')),
        (('.....aa......', '.aa..bb..aaa.', '..bb.bb.bsb..', 'aa.bbhhbb..aa', 'aabbbhhbbbbaa', '...bbbbbb....',
          '.abs.bb.bbb..', '.aa..aa...aa.'),
         ('...aa..aa....', 'aa..bb.bb.aa.', '.abb.bsb.bbaa', '...bbhhbb....', '..bbbhhbbbb..', 'aab..bb..bsaa',
          'aa..bb.bb..aa', '...aa...aa...')))



# the one that lies on the mat
SMALL_STAR = ('...aa..a..',
              '.a.bs.b.a.',
              '.bbbbbbbb.',
              '..bbhhbb..',
              'abbbhhbsba',
              '..bbbbbb..',
              '.ab.bs.bb.',
              '.a..aa..a.')


def anise(im, x0, y0, small, turn, sunk=0.0, dark=0.0):
    """A star anise with its middle at (x0, y0). turn counts small turns, each half the gap between two pods; sunk (0-1) is how far the
    foam has closed over its arms; dark takes it down a step."""
    rows = STAR[small][turn % 2]
    if turn % 4 > 1:
        rows = [r[::-1] for r in rows]
    h, w = len(rows), len(rows[0])
    ox, oy = round(x0 - (w - 1) / 2), round(y0 - (h - 1) / 2)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.' or (sunk > .4 and ch == 'a') or (sunk > .8 and j == h - 1):
                continue
            lit = .8 * ((w / 2 - i) / w + (h / 2 - j) / h)
            c = step(BARK, {'a': 1.7, 'b': 2.3, 's': 4.7, 'h': 3.4}[ch] + 1.1 * lit - dark)
            dot(im, ox + i, oy + j, mixc(c, FOAM[3], .6) if sunk > .8 and j == h - 2 else c)


def sticks(im, x0, y0):
    """Two rolled sticks of cinnamon, side by side, tied with red thread."""
    ang = math.radians(-24)
    ux, uy = math.cos(ang), math.sin(ang)

    def bark(t, s):
        if 5 <= t < 7:
            return col('#B82A30') if s > .3 or t >= 6 else col('#F04A44')
        return BARK[4 if s < -.45 else 1 if s < .05 else 3 if s < .6 else 2]          # bright, the seam, bright, shade
    for dx, dy, long in ((2.2, -3.9, 10.5), (0, 0, 12)):
        a = (x0 + dx, y0 + dy)
        b = (a[0] + long * ux, a[1] + long * uy)
        rod(im, (a[0], a[1] + 1), (b[0], b[1] + 1), 1.9, 1.9, lambda t, s: BARK[0])
        rod(im, a, b, 1.8, 1.8, bark)
        for i, j, q in ((-1, 0, 5), (-1, -1, 5), (0, -1, 5), (0, 1, 4), (-1, 1, 4), (0, 0, 0), (1, 0, 3)):       # its open end
            dot(im, a[0] - .5 + i, a[1] + j, BARK[q])
    for dx, dy in ((8, -1), (9, 0), (5, 1), (4, 2)):      # the bow's two ends
        dot(im, x0 + dx, y0 + dy, col('#F04A44'))


def pods(im, spots):
    rows = ('.gG.', 'gGLg', '.dg.')
    back = ('.Gg.', 'gLGd', '.gd.')
    pal = {'d': POD[0], 'g': POD[1], 'G': POD[2], 'L': POD[3]}
    for i, (x, y) in enumerate(spots):
        sprite(im, back if i % 2 else rows, pal, x, y)


CURL = ('..OO...OO..',
        '.OOowwOOoww',
        'OOokwOOokwO',
        'OokkOOokkOO',
        'oOoOOokoOOo',
        '.oookkooodk')




def peel(im, x0, y0):
    """A curl of orange peel, its pale pith showing on the inner side."""
    pal = {'o': PEEL[1], 'O': PEEL[2], 'w': PEEL[4], 'd': PEEL[0], 'k': col('#F2C88C')}
    sprite(im, CURL, pal, x0, y0)


def spoon(im, bowl, end):
    """A small brass spoon from its bowl to the end of its handle."""
    rod(im, (bowl[0], bowl[1] + 1), (end[0], end[1] + 1), .6, .8, lambda t, s: BRASS[0])
    rod(im, bowl, end, .6, .8, lambda t, s: BRASS[3] if int(t) % 7 else BRASS[4])
    for y in range(64):
        for x in range(64):
            e = math.hypot((x - bowl[0]) / 3.3, (y - bowl[1]) / 2.1)
            if e <= 1:
                im[y, x] = BRASS[4 if x < bowl[0] else 3] if e > .62 else BRASS[1 if y < bowl[1] else 2]


def wool(im, x0, y0, roll):
    """A ball of teal wool: strands wound round it in three directions, turning as it rolls."""
    r = 6.2
    for x in range(int(x0 - 6), int(x0 + 10)):
        dot(im, x, y0 + r, WOOD[0])
    for y in range(int(y0 - r) - 1, int(y0 + r) + 2):
        for x in range(int(x0 - r) - 1, int(x0 + r) + 2):
            dx, dy = x - x0, y - y0
            d = math.hypot(dx, dy) / r
            if d > 1.02:
                continue
            c, s_ = math.cos(roll), math.sin(roll)
            a, b = dx * c + dy * s_, dy * c - dx * s_
            if b < -.6 * a - 1.2:
                w = (a * .8 - b * .5) + .06 * (a + b) ** 2
            elif b > .5 * a + 1.6:
                w = (a * .35 + b * .95) - .05 * a * a
            else:
                w = (a * .9 + b * .45) + .04 * b * b
            strand = (w / 2.6) % 1
            s = 3.6 - 1.5 * (strand < .36) - 1.7 * d * d * (dx + dy > -1) - .34 * (dx + dy) / 2 + .4 * (dy < -2)
            dot(im, x, y, step(WOOL, s))


# ---- the tabby

HEAD = ('.k.......k.',
        'kck.....kck',
        'kkoososookk',
        'koosososook',
        'ooosososooo',
        'ooooooooooo',
        'soooooooooo',
        'ssoowwwooss',
        'koowwwwwook',
        '.kkowwwokk.',
        '..sooooos..',
        '.oossssooo.',
        '.soooooooo.',
        '.oossssoos.',
        '.soooooooo.',
        '.oossssoos.',
        '.soooooooo.')




def cat_at(p):
    """How many rows of the head show, where it looks, its mood and whether its nose is brown."""
    show = {7: 6, 8: 11, 17: 8}.get(p, 16 if 9 <= p <= 16 else 0)
    look = {7: (0, 0), 8: (0, 1), 9: (0, 1), 10: (1, 0), 11: (1, -1), 14: (0, 0), 15: (-1, 0), 16: (1, 0), 17: (1, 0)}.get(p, (0, 0))
    mood = {12: 'sniff', 13: 'sneeze'}.get(p, 'awake')
    return show, look, mood, p >= 13


def tabby(im, plan, p):
    show, (lx, ly), mood, brown = cat_at(p)
    if not show:
        return
    x0, y0 = plan.cat
    y0 += 16 - show
    if mood == 'sniff':
        y0 -= 1
    if mood == 'sneeze':
        x0, y0 = x0 + 1, y0 + 1
    pal = {'k': col('#4E342E'), 'o': col('#B48E6A'), 's': col('#6E4C3C'), 'w': col('#FAE4C0'), 'c': col('#E89C88')}
    sub = im.copy()
    sprite(sub, HEAD, pal, x0, y0)
    dark, green, light = col('#24101A'), col('#A8D060'), col('#F2F8C0')
    for ex in (2, 7):                                      # the eyes, two pixels wide
        if mood == 'awake':
            for i in (0, 1):
                for j in (0, 1):
                    dot(sub, x0 + ex + i, y0 + 5 + j, green if j else light)
            px = 1 if lx > 0 else 0 if lx < 0 else (1 if ex == 2 else 0)
            for j in ((0, 1) if ly == 0 else (1,) if ly > 0 else (0,)):
                dot(sub, x0 + ex + px, y0 + 5 + j, dark)
        else:
            for i in (0, 1):
                dot(sub, x0 + ex + i, y0 + 6, dark)
    for dx in (4, 5, 6):
        if brown or dx == 5:
            dot(sub, x0 + dx, y0 + 7, SPICE[0] if brown else col('#D2686A'))
    if brown:
        for dx in (5, 6):
            dot(sub, x0 + dx, y0 + 8, SPICE[1])
    if mood == 'sneeze':
        dot(sub, x0 + 5, y0 + 9, col('#8A3038'))
    im[:TABLE] = sub[:TABLE]


# ---- the mug and the foam

def speckles(plan):
    out, k = [], 0
    while len(out) < (24 if plan.art else 12) and k < 900:
        k += 1
        e, y = noise(k, 3, 11) * 1.7 - .85, plan.rim + 5 + noise(k, 5, 12) * (plan.foot - plan.rim - 10)
        x = round(plan.cx + e * plan.half(y))
        y = round(y)
        if all(abs(x - a) + abs(y - b) > 3 for a, b in out):
            out.append((x, y))
    return out


SPECKS = {art: speckles(PLANS[art]) for art in PLANS}


def handle(im, plan):
    """The mug's round handle, at its right."""
    cx, mid = plan.cx + plan.r - 1.5, plan.rim + (plan.foot - plan.rim) * .48
    rx, ry = (9.6, 9.0) if plan.art else (8.4, 6.6)
    t = 3.6 if plan.art else 3.0
    for y in range(64):
        for x in range(int(cx) - 1, 64):
            o = math.hypot((x - cx) / rx, (y - mid) / ry)
            i = math.hypot((x - cx) / (rx - t), (y - mid) / (ry - t))
            if o <= 1 and i > 1:
                a = math.atan2(y - mid, x - cx)
                im[y, x] = step(STONE, 4.4 - 1.7 * math.sin(a) - 1.0 * (o > .88) - .8 * (i < 1.2))


def mug(im, plan):
    cx, rim, foot = plan.cx, plan.rim, plan.foot
    low = 2.6 if plan.art else 2.1                         # how far the round foot bends down in the middle
    for y in range(int(rim), foot + 4):
        for x in range(cx - plan.r - 1, cx + plan.r + 2):
            e = (x - cx) / plan.r
            arc = math.sqrt(max(0, 1 - min(1, abs(e)) ** 2))
            yy = y - low * arc * (y - rim) / (foot - rim)  # a round body: its rows bend down in front
            hw = plan.half(min(yy, foot))
            if yy > foot or abs(x - cx) > hw:
                continue
            w = (x - cx) / hw
            s = 6.5 - 2.5 * max(0, abs(w + .34) - .2) ** 1.25 * 1.9 + .3 * bump(w, -.4, .3)
            s -= 1.3 * ((yy - rim) / (foot - rim)) ** 2.2
            if w < -.93:
                s -= .9
            line = foot - (3.6 if plan.art else 2.4) + .7 * math.sin(w * 4.2 + 1)
            if yy > line:                                  # the foot is bare clay below the glaze
                c = step(CLAY, s - 1.5 - (.9 if yy > foot - 1 else 0))
            elif yy > line - 1:
                c = step(STONE, s + .8)
            else:
                c = step(STONE, s)
            im[y, x] = c
    for i, (x, y) in enumerate(SPECKS[plan.art]):
        here = im[y, x]
        if y < foot - 4:
            im[y, x] = mixc(here, CLAY[1], .62 if i % 3 == 0 else .32)
    if plan.art:                                           # the lamp, mirrored in the glaze
        for i in range(8):
            for j in (0, 1):
                dot(im, cx - plan.r * .70 + j - (0 if 1 < i < 6 else -.6), rim + 9 + i, STONE[8])
    else:
        for i in range(5):
            dot(im, cx - plan.r * .72, rim + 6 + i, STONE[8])


def dust(plan, x, y):
    """How much cinnamon lies at (x, y) of the foam after a fresh dusting, 0-1: a sprinkling, thicker to the left."""
    g = math.hypot((x - plan.cx + 2) / (plan.r * .80), (y - plan.rim + plan.puff * .75) / (plan.ry * 1.05))
    return max(0, min(1, 1.5 - 1.25 * g)) * (.45 + .75 * noise(x, y, 31)) * (.65 + .6 * noise(x // 3, y // 2, 33))


def foam(im, plan, p, star):
    """The rim, a line of tan chai, and the thick cap of foam with its cinnamon."""
    cx, rim, ry = plan.cx, plan.rim, plan.ry
    R = plan.half(rim)
    bare = {13: .45, 14: .85, 15: 1, 16: 1, 17: 1, 18: 1, 19: 1, 20: 1, 21: .55, 22: .12}.get(p, 0)      # blown off, then dusted again
    cap = {}
    for x in range(math.ceil(cx - R), math.floor(cx + R) + 1):
        e = (x - cx) / (R + .3)
        arc = math.sqrt(max(0, 1 - e * e))
        edge = round(rim + ry * arc)                       # the near rim, the chai inside it, then the foam
        billow = .6 * math.cos(e * 6.6 + 1.5)              # broad billows along its top
        top = rim - (ry + plan.puff - 1.4) * arc ** .8 - billow * arc
        end = abs(e) > .9
        im[edge, x] = step(STONE, 7.8 - 3.2 * max(0, e + .1))
        im[edge + 1, x] = step(STONE, 5.2 - 3.0 * max(0, e + .1))
        if not end:
            im[edge - 1, x] = CHAI[2 if e < -.2 else 1 if e < .55 else 0]
        for y in range(round(top), edge - (0 if end else 1)):
            v = (y - top) / max(1, edge - 2 - top)         # 0 at the far top, 1 at the near edge
            s = 5.6 - 2.2 * max(0, e + .05) - 1.5 * max(0, v - .7) / .3 + .4 * billow * (v < .35) - .9 * (e < -.9)
            c = step(FOAM, s)
            q = dust(plan, x, y) * (1 - .9 * bare)
            if q > .16:
                c = mixc(c, step(SPICE, 2.4 - 1.2 * max(0, e)), .84 if q > .62 else .56 if q > .38 else .26)
            im[y, x] = c
            cap[x, y] = v
    if star:
        dy, turn, sunk = star
        sx, sy, size = star_place(plan)
        for (x, y), v in cap.items():                      # clean foam rises round it
            e = math.hypot((x - sx) / (size + 1.3), (y - sy) / (size * .7 + 1.0))
            if e <= 1:
                im[y, x] = FOAM[5 if x < sx + 3 else 4] if v < .8 else FOAM[3]
        anise(im, sx, sy + dy, not plan.art, turn, sunk, dark=.4)


def star_place(plan):
    return plan.cx - 1, plan.rim - plan.puff * .5 - .3, (7.4 if plan.art else 6.0)


def star_at(p):
    """The star's height on the foam, its turn, and how far the foam has closed round it."""
    return {4: (-1, 0, 0), 5: (0, 0, 0), 6: (-1, 1, 0), 7: (0, 1, 0), 8: (0, 1, .5)}.get(p, (0, 1, 1) if 9 <= p <= 17 else None)


def puff(im, plan, p):
    """The cinnamon the sneeze blows off the foam: one soft brown cloud that rises, spreads and thins."""
    if not 13 <= p <= 17:
        return
    age = p - 13
    k = 1.25 if plan.art else 1
    x0, y0 = plan.cx + (1 + 3.4 * age) * k, plan.rim - plan.puff - (1.5 + (1.7 if plan.art else .3) * age) * k
    for dx, dy, r in ((0, 0, 4.2), (4.5, -.8, 3.4), (-4.2, .8, 3.0), (2, 1.4, 3.2)):
        for y in range(64):
            for x in range(64):
                d = math.hypot((x - x0 - dx * (1 + .22 * age)) / 1.35, y - y0 - dy) / (r * k * (1 + .14 * age))
                a = (.62, .55, .4, .24, .1)[age] * (1 - d) * 1.5 + .12 * (noise(x // 2, y // 2, 60 + age) - .5) * (d < 1)
                if a > .06:
                    if not plan.art and y < 30:
                        a *= max(0, (y - 27) / 3) if x < 56 else 1
                    im[y, x] = mixc(im[y, x], SPICE[2], min(.6, round(a * 8) / 8))


# ---- the hand in its long sleeve

def hand_at(plan, p):
    """(what it holds, where its fingertips are) or None."""
    sx, sy, _ = star_place(plan)
    far = {'art': (58, 2), 'face': (66, 32)}['art' if plan.art else 'face']
    up, over = (7, 9.4) if plan.art else (2.4, 4.6)         # how high it holds the star, and the sieve
    return {2: ('star', mid(far, (sx + 5, sy - up), .5)), 3: ('star', (sx + 4, sy - up)), 4: ('', (sx + 8, sy - up - .5)), 5: ('', mid(far, (sx + 5, sy - up), .35 if plan.art else .55)),
            17: ('spoon', mid(far, (sx + 14, sy - 1), .5)), 18: ('spoon', (sx + 14, sy - 1.2)), 19: ('lift', (sx + 19, sy - up - 2 if plan.art else sy - 4)),
            20: ('sieve', mid(far, (sx + 14, sy - over), .5)), 21: ('sieve', (sx + 12, sy - over)), 22: ('sieve', (sx + 10, sy - over)),
            23: ('sieve', mid(far, (sx + 12, sy - over), .3 if plan.art else .6))}.get(p)


def mid(a, b, t):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def hand(im, plan, p):
    at = hand_at(plan, p)
    if not at:
        return
    what, (x, y) = at
    big = 1.15 if plan.art else 1
    sub = im.copy()
    if what == 'star':
        anise(sub, x - 4, y + 2, not plan.art, 0)
    elif what in ('spoon', 'lift'):
        bx, by = x - 14, y + (3.2 if what == 'spoon' else 2.0)
        spoon(sub, (bx, by), (x + 2, y + .5))
        if what == 'lift' or p == 18:
            anise(sub, bx, by - 2, not plan.art, 1)
    elif what == 'sieve':
        sieve(sub, x - 9, y + .5, (x + 1, y), plan)
    # the forearm: from the fingers up and away to the right, past the panel's edge
    r = 4.4 if plan.art else 3.6
    a, b = (x + 7.5 * big, y + .4), (x + 7.5 * big + 24, y - 14)
    if not plan.art:                                       # on the face it stays level until it is past the clock
        a, b = (x + 7.5, 31.6), (max(58, x + 10), 31.6)

    def knit(t, s):
        q = 3.3 - 1.6 * s
        if t < 3.2:                                        # the ribbed cuff, pulled over the palm
            return step(MUSTARD, q + .6 - (1.5 if int((s + 1) * r) % 2 else 0))
        if t < 4.2:
            return step(MUSTARD, q - 1.5)
        return step(MUSTARD, q - (.6 if int(t + abs(s) * 2) % 4 == 0 else 0))
    rod(sub, (x + 1.5, y + 3.2 * big), (x + 8, y + 2.2), 1.3 * big, 1.6 * big, lambda t, s: step(SKIN, 1.6 - s))      # the thumb
    for i, (dx, dy) in enumerate(((1.2, 1.5), (0, -.4), (1.4, -2.2))):      # three fingertips out of the cuff
        rod(sub, (x + dx, y + dy * big), (x + 8, y + dy * .9), 1.15 * big, 1.4 * big,
            lambda t, s: step(SKIN, 4.2 if t < .3 and s < .3 else 3.0 - 1.4 * max(0, s)))
    if not plan.art:
        rod(sub, b, (b[0] + 14, b[1] - 11), r + .2, r + .4, lambda t, s: knit(t + 8, s))
    rod(sub, a, b, r, r * (1.12 if plan.art else 1), knit)
    if not plan.art:                                       # nothing may change round the clock
        sub[:28, 10:55] = im[:28, 10:55]
    im[:] = sub


def sieve(im, x0, y0, grip, plan):
    """A small brass sieve with cinnamon in it."""
    r = 5.4 if plan.art else 4.6
    rod(im, (x0 + r - 1, y0), grip, .6, .7, lambda t, s: BRASS[3])
    for y in range(int(y0), int(y0 + r) + 1):
        for x in range(int(x0 - r), int(x0 + r) + 2):
            d = math.hypot(x - x0, (y - y0) * 1.5) / r
            if d <= 1:
                im[y, x] = BRASS[4] if y == int(y0) else SPICE[1 if (x + y) % 2 else 2] if d < .8 else BRASS[2]


def falling(im, plan, p):
    """Cinnamon from the sieve, as one soft band."""
    if p not in (21, 22):
        return
    sx, sy, _ = star_place(plan)
    x0, y0 = hand_at(plan, p)[1]
    x0 -= 9
    for y in range(int(y0) + 3, int(sy) + 2):
        for x in range(64):
            a = .55 * max(0, 1 - ((x - x0) / (5.2 + .12 * (y - y0))) ** 2)
            a *= .8 + .2 * math.sin(x * 1.1 + y * .3)
            if a > .08:
                im[y, x] = mixc(im[y, x], SPICE[2], round(a * 8) / 8)


# ---- steam

def steam(im, plan, k):
    """Broad slow curls. A curl is a soft ribbon along a path that sways; swells travel up it, whole periods a loop."""
    u = k / N
    if plan.art:
        curls = ((lambda h: plan.cx - 4 + 7.5 * h ** .9 * math.sin(2 * math.pi * (h * 1.1 - u) + .4) + 6 * h, 17, 20, 3.0, 1.0, 0),
                 (lambda h: plan.cx + 8 + 4.5 * h ** .9 * math.sin(2 * math.pi * (h * .9 - u) + 1.2) + 5 * h, 19, 12, 2.1, .8, .62))
    else:
        curls = ((lambda h: plan.cx + 9 + 13.5 * ease(h * 2.6) + 2.4 * math.sin(2 * math.pi * (h * 1.7 - u) + .4) * min(1, 2.5 * h), 34, 34, 2.4, 1.0, 0),
                 (lambda h: plan.cx - 7 + 3 * h + 1.2 * math.sin(2 * math.pi * (h * .8 - u) + 2), 33, 6, 2.0, .7, .45))
    yy, xx = np.mgrid[0:64, 0:64]
    for path, y0, tall, wide, strong, ph in curls:
        most = np.zeros((64, 64))
        for i in range(tall * 2 + 1):                      # the ribbon as soft rounds strung along its path
            h = i / (tall * 2)
            swell = .66 + .34 * math.sin(2 * math.pi * (h * 1.3 - 2 * u + ph))
            env = min(1, h * 4 + .2) * min(1, (1 - h) * 2.1) * swell * strong
            w = wide * (.7 + .6 * h)
            d2 = ((xx - path(h)) ** 2 + (yy - (y0 - h * tall)) ** 2) / w ** 2
            most = np.maximum(most, env * np.exp(-1.3 * d2))
        most *= .84
        if not plan.art:                                   # it fades out before the clock's space
            side = np.clip((xx - 54) / 1.5, 0, 1)
            most *= np.maximum(side, np.clip((yy - 27) / 3, 0, 1))
        most = np.round(most * 40) / 40
        im += (STEAM - im) * most[..., None]


# ---- one frame

def still(plan):
    im = window(plan.art)
    table(im)
    return im


STILL = {art: still(PLANS[art]) for art in PLANS}


def wool_at(p):
    return {6: .7, 7: 1.6, 8: 2.2, 18: 1.4, 19: .6}.get(p, 2.4 if 9 <= p <= 17 else 0)


def scene(p, k, art):
    plan = PLANS[art]
    im = STILL[art].copy()
    sub = im.copy()
    rain(sub, art, k)
    im[:RAIL] = sub[:RAIL]
    tabby(im, plan, p)
    mat(im, plan)
    roll = wool_at(p)
    wool(im, plan.ball[0] + roll, plan.ball[1], roll / 6.2 * 1.6)
    handle(im, plan)
    mug(im, plan)
    foam(im, plan, p, star_at(p))
    sticks(im, 3, 60)
    sprite(im, SMALL_STAR, {'b': BARK[1], 'a': BARK[0], 'h': BARK[4], 's': BARK[5]}, 19, 54)
    peel(im, 53, 45)
    pods(im, ((48, 53), (53, 55), (58, 54)))
    if not 17 <= p <= 19:
        spoon(im, (50, 60), (64, 58))
    falling(im, plan, p)
    puff(im, plan, p)
    low = im.copy()                                       # over the mug the steam moves with the poses
    steam(im, plan, k)
    steam(low, plan, 2 * p)
    top = int(plan.rim - plan.ry - plan.puff)
    im[top:] = low[top:]
    hand(im, plan, p)
    return np.clip(np.round(im), 0, 255)


def frame(k, art):
    return scene(k // 2, k, art)


def blinks(fr):
    """The pixels that go up, down and up again (or the reverse) within half a second."""
    lum = np.stack([f @ (.299, .587, .114) for f in fr])
    d = np.roll(lum, -1, 0) - lum
    out = set()
    for y, x in zip(*np.nonzero(np.abs(d).max(0) >= 6)):
        turns = []
        for k in range(2 * N):
            v = d[k % N, y, x]
            if abs(v) >= 6 and (not turns or turns[-1][1] != (v > 0)):
                turns.append((k, v > 0))
        if any(b[0] - a[0] <= 2 for a, b in zip(turns, turns[2:])):
            out.add((int(x), int(y)))
    return out


def as_dict(im):
    return {(x, y): hexc(im[y, x]) for y in range(64) for x in range(64)}


def paint(v):
    """The still pixels are the backdrop; every pixel that changes is in the one moving layer."""
    fr = [frame(k, v.art) for k in range(N)]
    for _ in range(5):
        bad = blinks(fr)
        if not bad:
            break
        DRY[v.art] |= bad
        fr = [frame(k, v.art) for k in range(N)]
    fr = [as_dict(f) for f in fr]
    moving = {q for q in fr[0] if any(f[q] != fr[0][q] for f in fr)}
    if not v.art:
        bad = [q for q in moving if 10 <= q[0] <= 54 and q[1] < 28]
        assert not bad, f'something moves by the clock: {bad[:8]}'
    for q, c in fr[0].items():
        if q not in moving:
            v.back.put(*q, C(c))
    v.anim('life', [{q: f[q] for q in moving} for f in fr], lit=False)


if __name__ == '__main__':
    ck.build(SLUG, paint, META, n=N, speed_ms=200, background={"gradient": ['#1C162E', '#463350']})
