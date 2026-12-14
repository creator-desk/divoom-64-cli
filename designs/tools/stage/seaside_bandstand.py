"""seaside-bandstand: Bandstand, the seventh of Music III: Summer Festival. A brass band on a seaside promenade
at bright midday. An octagonal Victorian bandstand of our own stands against a deep blue sea like a little
crown: slender white iron columns, lacy white arches between them under a scalloped valance, a low railing with a
mint handrail, a white plinth with mint panels, and a mint ogee roof with white ribs, flared at the eave and
swelling to a dome, topped with a round gold ball on a short spike. Inside plays a small band in navy jackets and
peaked caps with gold bands and buttons: two cornets raised high, a tuba with its bell over the player's
shoulder, a bass drum with red hoops and, in the art version, a euphonium. Behind, a long pier on legs runs out to
sea, small white sails stand on the horizon and gulls circle over the pier, under a pale sky with a few puffy
clouds. The promenade's white railing runs along the sea; on the paving stand rows of striped deckchairs in
red-and-white and blue-and-white: a man lying back with a newspaper tented over his face, three listeners seen
from behind (one in a straw hat), and a listener with a big strawberry ice cream beside an ice cream cart with a
striped canopy and its vendor. In the art version a child holds a red balloon and a small brown dog wags its tail.

The story, once a loop (48 frames on the shared beat of three, 32 moments): frame 0 shows the band mid-tune, the
first cornet raised and catching the sun, and a gull on the roof's shoulder. The band plays: the bells of the
cornets, the euphonium and the tuba catch the sun in turn, each glint swelling and fading; the bass drummer's
beater swings to the drum and back; the tuba's bell bobs. Two listeners nod. On the last phrase the gull opens
its wings, drops from the roof, glides down past the band, takes the scoop from the listener's cone and flies off
over the sea with it. The lady in the straw hat stands to watch, then sits again and her deckchair sags under
her. The listener looks at the empty cone, then up; the vendor leans over the counter and tops it up with a fresh
scoop, and a new gull glides in and lands on the roof as the band begins again where the loop began. The sea's
sparkles swell and fade slowly all the time.

How it keeps calm: everything changes on the shared beat (two frames that may change, one that holds); glints
and sparkles swell over several moments and nothing blinks. The face keeps the pale sky still behind the clock
and date (the dark pair): the bandstand, the sea, the deckchairs and the gull's flight lie below row 28, and the
circling gulls and the arriving gull keep to the side columns above it. The art version raises a larger
bandstand into the sky with clouds and gulls wheeling, and adds the euphonium, the child and the dog."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, mix, stops_colour  # noqa: E402

SLUG = 'seaside-bandstand'
FRAMES = 48
SPEED = 200
STEPS = 32
META = {"title": "Bandstand", "category": "creative",
        "description": "A brass band plays in a white and mint bandstand on a sunny promenade, deckchairs round it, "
                       "while a gull eyes a listener's ice cream. #music #seaside #pixelart"}

# The clock and date in the dark pair, for a light midday sky.
TEXT = ('#0A1840', '#5C0A38')

SKY = [(0, '#94CDF0'), (10, '#A8D7F3'), (20, '#BDE1F5'), (28, '#D0EAF7'), (34, '#DCF0F8')]
ART_SKY = [(0, '#86C6EE'), (12, '#9CD2F2'), (24, '#B6DEF5'), (34, '#D4ECF8')]


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


def over(im, mask, c, a=1.0):
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + np.asarray(c) * m


def put(im, x, y, c, a=1.0):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + np.asarray(c) * a


def spr(im, rows, legend, x0, y0, flip=False):
    """Paint a character grid with its top left at (x0, y0); flip mirrors it."""
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and legend[ch] is not None:
                x = x0 + (w - 1 - i if flip else i)
                put(im, x, y0 + j, col(legend[ch]) if isinstance(legend[ch], str) else legend[ch])
    return im


def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


# ---- geometry of each version

G = {
    False: dict(horizon=30, cx=31.5, R=17.5, apex=28, eave=35, val=2, floor=52, rail=48, plinth=55, ngore=7,
                finial=25, pier_y=33, wall=42, col_w=1, depth=2),
    True: dict(horizon=33, cx=31.5, R=25.0, apex=11, eave=26, val=2, floor=47, rail=43, plinth=52, ngore=9,
               finial=6, pier_y=36, wall=44, col_w=2, depth=4),
}

WHITE, WHITE_SH, WHITE_DK = col('#FAFCF6'), col('#BCD2CC'), col('#86A49E')
MINT, MINT_LT, MINT_DK, TEAL = col('#74D2AE'), col('#A6EACA'), col('#3A9A7E'), col('#1C5A4C')
GOLD, GOLD_LT, GOLD_DK = col('#F2C23E'), col('#FFF0A8'), col('#A8741C')


def sky(art):
    stops = ART_SKY if art else SKY
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    return im


SEA = [(0, '#2C78C0'), (3, '#3488CC'), (8, '#3E98D4'), (14, '#4CA8DC')]


def sea(im, art, t):
    g = G[art]
    h = g['horizon']
    for y in range(h, N):
        im[y, :] = col(stops_colour(SEA, y - h))
    # soft bars of lighter water, still; their brightness moves
    rng = np.random.RandomState(5)
    for i in range(26 if art else 20):
        y = h + 1 + int(rng.rand() ** 1.3 * 12)
        x = rng.randint(0, N)
        ln = 2 + int(rng.rand() * 3) + (y - h) // 4
        for dx in range(ln):
            put(im, x + dx, y, col('#7CC4EC'), .5)
    return im


def sparkles(im, art, t):
    g = G[art]
    h = g['horizon']
    rng = np.random.RandomState(11)
    for i in range(14 if art else 10):
        y = h + 1 + int(rng.rand() * 11)
        x = rng.randint(0, N)
        ph = rng.rand()
        a = max(0.0, math.sin(2 * math.pi * (t / STEPS * 2 + ph))) ** 2
        put(im, x, y, col('#F4FCFF'), .85 * a)
        put(im, x + 1, y, col('#CDEEFF'), .5 * a)
    return im


def clouds(im, art):
    """A few puffy clouds: on the face only in the side columns."""
    spots = [(4, 9, 7, 2.6), (58, 14, 6, 2.4), (60, 4, 4, 1.8)] if not art else \
        [(8, 8, 9, 3.2), (24, 4, 6, 2.2), (50, 10, 10, 3.4), (60, 22, 6, 2.4), (14, 24, 6, 2.0)]
    for x, y, w, r in spots:
        m = np.zeros((N, N), bool)
        for i in range(-2, 3):
            m |= disc(x + i * w / 4.5, y - (1.2 - abs(i) * .5) * r * .6, r * (1 - abs(i) * .18), 1.25)
        m &= CY <= y + r * .5
        if not art:
            m &= (CX < 10) | (CX > 54)
        base = m & ~np.roll(m, -2, 0)
        im = over(im, m, col('#FFFFFF'))
        im = over(im, base, col('#DDEEF8'))
    return im


def pier(im, art):
    """A long pier on legs, out to the left, with a low rail."""
    g = G[art]
    y = g['pier_y']
    x1 = 20 if not art else 14
    for x in range(0, x1):
        put(im, x, y, col('#B8946A'))
        put(im, x, y + 1, col('#6A4C3A'))
        if x % 2 == 0:
            put(im, x, y - 1, col('#F2F4EE'))
        put(im, x, y - 2, col('#F2F4EE'), .9)
        if x % 4 == 1:
            for j in range(2, (5 if not art else 6)):
                put(im, x, y + j, col('#4A3A40'))
            put(im, x, y + (5 if not art else 6), col('#7FBAE0'), .6)
    return im


def sea_wall(im, art):
    """The promenade's white railing along the sea, then the paving."""
    g = G[art]
    w = g['wall']
    for y in range(w + 3, N):
        im[y, :] = col('#E8D8B6') * (1 - .03 * ((y - w) % 2))
    for x in range(N):
        put(im, x, w, col('#FAFCF6'))
        put(im, x, w + 2, col('#DCE6E4'))
        if x % 4 == 2:
            put(im, x, w + 1, col('#FAFCF6'))
            put(im, x, w + 3, col('#B6A486'))
        else:
            put(im, x, w + 1, col('#5CA6D6'))
    for x in range(N):
        put(im, x, w + 3, col('#CDBB98'))
    return im


# ---- the bandstand

def roof_w(g, y):
    """The roof's half-width at row y: an ogee, flared at the eave and swelling to a dome at the top."""
    u = min(1.0, max(0.0, (g['eave'] - y + .5) / (g['eave'] - g['apex'] + 1)))
    return (g['R'] + 1.6) * (.6 * (1 - u) ** 3.4 + .4 * math.sqrt(max(0.0, 1 - u ** 2.2))) + .3


def bandstand(im, art):
    g = G[art]
    cx, R = g['cx'], g['R']
    cols = [cx + s * R * f for s in (-1, 1) for f in (.5, .95)]
    cols = sorted(int(math.floor(c)) for c in cols)
    top = g['eave'] + g['val']
    # spandrels: lace arches across each bay under the valance
    depth = g['depth']
    bays = list(zip(cols, cols[1:]))
    for a, b in bays:
        mid, half = (a + b) / 2, (b - a) / 2
        for x in range(a, b + 1):
            u = min(1.0, abs(x + .5 - mid - .5) / half)
            d = depth * (1 - math.sqrt(max(0.0, 1 - u * u))) ** .8
            for j in range(int(round(d)) + 0):
                put(im, x, top + j, WHITE if (x + j) % 3 else WHITE_SH)
            put(im, x, top + int(round(d)), WHITE_SH, .7)
    # columns: slender, white, a capital and a foot
    for c in cols:
        for y in range(top, g['floor']):
            put(im, c, y, WHITE)
            if g['col_w'] == 2:
                put(im, c + 1, y, WHITE_SH)
        put(im, c - 1, top, WHITE)
        put(im, c + g['col_w'], top, WHITE_SH)
    # railing between the columns: mint rails, white balusters
    for x in range(cols[0], cols[-1] + 1):
        put(im, x, g['rail'], MINT)
        put(im, x, g['floor'] - 1, MINT_DK)
        for y in range(g['rail'] + 1, g['floor'] - 1):
            if x % 2 == 0:
                put(im, x, y, WHITE)
    # plinth: a white floor edge, mint panels
    half = R + 1
    for y in range(g['floor'], g['plinth'] + 1):
        for x in range(int(cx - half), int(cx + half) + 1):
            inner = y not in (g['floor'], g['plinth']) and not any(abs(x - q) <= 1 for q in cols) \
                and x > cx - half + 1 and x < cx + half - 1
            c = MINT if inner else WHITE
            if inner and y == g['floor'] + 1:
                c = MINT_DK
            if y == g['plinth']:
                c = WHITE_SH
            put(im, x, y, c)
    # the valance: a white band with a scalloped edge
    for x in range(int(cx - R - 2), int(cx + R + 2) + 1):
        put(im, x, g['eave'], WHITE)
        if (x - int(cx)) % 3 != 1:
            put(im, x, g['eave'] + 1, WHITE_SH)
    # the roof: a mint ogee with white ribs, lit from the upper left, a gold ball on top
    for y in range(g['apex'], g['eave']):
        w = roof_w(g, y)
        u = (g['eave'] - y) / (g['eave'] - g['apex'])
        for x in range(int(cx - w - 1), int(cx + w + 1) + 1):
            dx = x + .5 - cx
            if abs(dx) > w:
                continue
            phi = math.asin(max(-1, min(1, dx / w)))
            light = .8 + .2 * math.cos(phi + .7) + .08 * u
            c = MINT * light
            if dx > w * .55:
                c = MINT * .78 + MINT_DK * .22
            if abs(dx) > w - 1:
                c = MINT_DK if dx > 0 else MINT * .9
            put(im, x, y, c)
        for i in range(1, g['ngore']):
            xr = cx + w * math.sin(-math.pi / 2 + i * math.pi / g['ngore'])
            if abs(xr - cx) < w - 1.2:
                put(im, math.floor(xr), y, WHITE if xr < cx + w * .3 else WHITE_SH, .85)
        if y == g['eave'] - 1:
            for x in range(int(cx - w), int(cx + w) + 1):
                put(im, x, y, WHITE_SH if x > cx + w * .5 else WHITE)
    # finial
    # the finial: a round gold ball, its corners half-mixed with the sky, on a short spike
    f, c = g['finial'], int(cx - .5)
    for y in range(f + 3, g['apex']):
        put(im, c, y, GOLD_DK)
    for (dx, dy), (colour, a) in {(-1, 0): (GOLD, .45), (0, 0): (GOLD_LT, 1), (1, 0): (GOLD, .45),
                                  (-1, 1): (GOLD, 1), (0, 1): (GOLD, 1), (1, 1): (GOLD_DK, 1),
                                  (-1, 2): (GOLD_DK, .45), (0, 2): (GOLD_DK, 1), (1, 2): (GOLD_DK, .45)}.items():
        put(im, c + dx, f + dy, colour, a)
    return im



# ---- the band: navy jackets, peaked caps, brass

UNI = {'C': '#1C2858', 'c': '#3A4E92', 'K': '#0C0E24', 'Y': '#F2C23E', 'N': '#22306C', 'n': '#141C46',
       'L': '#4058A8', 'b': '#D49A2C', 'l': '#FFE07A', 'd': '#8A561A', 'w': '#F6F2E6', 'r': '#C8303A',
       'R': '#8C1E2A', 'e': '#2A1A1A', 'k': '#5A4A3A'}
SKINS = [('#F2C09A', '#C88868'), ('#9A5E3C', '#6E3E26'), ('#D8A074', '#A87050'), ('#6A3E2A', '#4A2818'),
         ('#E8B48E', '#B07A5A')]


def legend(i, **more):
    s, S = SKINS[i % len(SKINS)]
    out = dict(UNI, s=s, S=S)
    out.update(more)
    return out


BAND = {
    False: {
        'cornet': ['.......l',
                   '.cC...lb',
                   'CKKK..b.',
                   '.sss.b..',
                   '.sSsb...',
                   'NLYbs...',
                   'NLYNn...',
                   'NNYNn...',
                   'NNNNn...'],
        'tuba': ['llllll...',
                 'leeeel...',
                 '.dbbd..cC',
                 '..dbd.CKK',
                 '...db.sss',
                 '...dbbsSs',
                 '..NdbNNYN',
                 '.NNdlbNYN',
                 '.NNdbbNNN',
                 '.NNNdNNNN'],
        'drum': ['..cC....',
                 '.CKKK...',
                 '..sss...',
                 'N.rrrN..',
                 '.rwwwR..',
                 'rwwwwwR.',
                 'rwwwwwR.',
                 'rwwwwwR.',
                 '.rwwwR..',
                 '..rRR...'],
    },
    True: {
        'cornet': ['..........l',
                   '..ccC....lb',
                   '.CCCCC..lbd',
                   '..YYY..bd..',
                   '.KKKKK.b...',
                   '..ssss.b...',
                   '..sSssb....',
                   '..sssbs....',
                   '.NLYNbbs...',
                   'NNLNYNNn...',
                   'NNLYNNNn...',
                   'NNLNYNNn...',
                   'NNLYNNNn...'],
        'tuba': ['lllllll......',
                 'leeeeel......',
                 '.dbbbbd...ccC',
                 '..dbbd...CCCCC',
                 '...db.....YYY.',
                 '...db....KKKKK',
                 '...db.....sss.',
                 '...db.....sSs.',
                 '...dbbbbb.sss.',
                 '..NdbNNNbNYNN.',
                 '.NNdbbbbNNYNN.',
                 'NNNdlllbNYNNN.',
                 'NNNdbbbbdNYNN.',
                 'NNNNdbbdNNNNN.'],
        'drum': ['....ccC.....',
                 '...CCCCC....',
                 '....YYY.....',
                 '...KKKKK....',
                 '....ssss....',
                 '..NNsSssNN..',
                 '.NN.rrrrNNN.',
                 '...rwwwwrR..',
                 '..rwwwwwwrR.',
                 '..rwwwwwwrR.',
                 '..rwwwwwwrR.',
                 '..rwwwwwwrR.',
                 '...rwwwwrR..',
                 '....rrrRR...'],
        'euph': ['ld.......',
                 'lbd......',
                 '.lbd.cC..',
                 '..bdCCCC.',
                 '..bd.YY..',
                 '..bdKKKK.',
                 '..bd.sss.',
                 '..bd.sSs.',
                 '.Nbbbbss.',
                 'NNblbbnN.',
                 'NNbbbdnN.',
                 'NNbbbdnN.',
                 'NNNbdNNN.'],
    },
}
# Where each player stands: (kind, x of the sprite's left, row of its top, skin, mirrored)
PLACES = {
    False: [('cornet', 14, 39, 0, False), ('tuba', 23, 37, 1, False), ('drum', 32, 38, 2, False),
            ('cornet', 41, 39, 3, True)],
    True: [('cornet', 9, 29, 0, False), ('tuba', 20, 27, 1, False), ('cornet', 37, 28, 3, False),
           ('drum', 28, 30, 2, False), ('euph', 46, 29, 4, False)],
}


def bump(t, peak, width=3.0):
    """A soft swell that peaks at step `peak` and is gone `width` steps either side (looping)."""
    d = abs((t - peak + STEPS / 2) % STEPS - STEPS / 2)
    return math.cos(math.pi / 2 * min(1.0, d / width)) ** 2


# When each bell catches the sun: cornets in turn, then the euphonium and the tuba.
GLINTS = {'cornet0': (0, 16), 'cornet3': (4, 20), 'euph4': (8, 24), 'tuba1': (12, 28)}
# The bass drum's beater: on the drum on the strong beats, raised between.
BEATER = {False: {'up': [(38, 42, 'k'), (39, 41, 'k'), (39, 40, 'w')], 'hit': [(38, 43, 'k'), (37, 44, 'w')]},
          True: {'up': [(39, 37, 'k'), (40, 36, 'k'), (41, 35, 'k'), (41, 34, 'w'), (42, 34, 'w')],
                 'hit': [(39, 38, 'k'), (38, 39, 'k'), (37, 40, 'w'), (37, 41, 'w')]}}


def band(im, t, art):
    hit = (t // 2) % 2 == 0
    for kind, x, y, i, flip in PLACES[art]:
        rows = BAND[art][kind]
        dy = 1 if kind == 'tuba' and (t // 4) % 2 == 1 else 0
        lg = legend(i, e='#4A2A0C')
        im = spr(im, rows, lg, x, y + dy, flip)
        peaks = GLINTS.get(f'{kind}{i}')
        if peaks:
            a = max(bump(t, p) for p in peaks)
            w = max(len(r) for r in rows)
            bells = [(i_, j) for j, r in enumerate(rows[:3]) for i_, ch in enumerate(r) if ch == 'l']
            for i_, j in bells:
                px = x + (w - 1 - i_ if flip else i_)
                put(im, px, y + dy + j, col('#FFFFFF'), .9 * a)
                for ddx, ddy in ((-1, 0), (1, 0), (0, -1)):
                    if 0 <= y + dy + j + ddy:
                        put(im, px + ddx, y + dy + j + ddy, col('#FFF6C8'), .35 * a)
    for bx, by, c in BEATER[art]['hit' if hit else 'up']:
        put(im, bx, by, col(UNI[c]) if c != 'w' else col('#F4ECDC'))
    return im


# ---- gulls

GULL = {'w': '#FAFAF6', 'v': '#D4DAE0', 'g': '#9AA6B4', 'G': '#6C7888', 'K': '#1E2026', 'y': '#F2C23E',
        'o': '#E08A5A', 'p': '#F49AB4'}
PERCH = ['...ww.',
         '..wwwy',
         'GggwV.',
         'KGggv.',
         '..o.o.']
FLY = {'up': ['K.......',
              'Gg......',
              '.gg..ww.',
              '..ggwwwy',
              'vwwwwww.',
              '..vv....'],
       'glide': ['KGggg...',
                 '..gggww.',
                 '.vwwwwwy',
                 '..vvv...'],
       'down': ['.....ww.',
                '.vwwwwwy',
                '..ggg...',
                '..Gg....',
                '..K.....']}
FAR = {'up': ['G...G', '.gwg.'], 'down': ['.gwg.', 'G...G']}


def far_gulls(im, t, art):
    """Two gulls circling slowly over the pier; on the face they keep to the left columns above row 28."""
    if art:
        paths = [(9, 22, 6, 3, 0.0), (11, 26, 5, 2.4, .5), (44, 8, 8, 3, .25)]
    else:
        paths = [(4, 21, 3, 3, 0.0), (4, 25, 3, 2, .5)]
    for cx, cy, rx, ry, ph in paths:
        a = 2 * math.pi * (t / STEPS + ph)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        pose = 'up' if (t // 2) % 2 == 0 else 'down'
        im = spr(im, FAR[pose], GULL, int(round(x)) - 2, int(round(y)))
    return im


# ---- deckchairs and listeners

def chair_back(im, x, y, stripe, hair, hat=False, up=0, sag=0):
    """A deckchair seen from behind, its sitter's head over the canvas. up: the sitter stands, so many rows
    higher; sag: the canvas hangs a row lower under someone who has just sat down."""
    lg = {'W': '#8A5A30', 'w': '#B07C44', 'R': stripe, 'r': mix(stripe, '#20101C', .3), 'x': '#FBF8EE',
          'X': '#D6D0C2', 'h': hair[0], 'H': hair[1], 'a': '#F2DC96', 'A': '#C8A858', 'b': '#3C6EC8',
          'T': '#7A9AD8', 't': '#5A78B8', 's': '#E8B48E'}
    if hat:
        head = ['..aaaA...', '.aabbbaA.', 'aaaaaaaAA', '..hhhH...']
    else:
        head = ['...hhH...', '..hhhhH..', '..hhhhH..']
    top = y - len(head) + 1 - up + sag
    if up:
        im = spr(im, ['..sssS...'] + ['.TTTTTt..'] * (up + 1), lg, x, top + len(head))
    im = spr(im, head, lg, x, top)
    body = ['w.......W',
            'wRxRxRxRW',
            'wRxRxRxRW',
            'wrXrXrXrW',
            'w.rXrXr.W' if not up else 'w.......W',
            'w.......W',
            'W.......W']
    if sag and not up:
        body[4] = 'wrXrXrXrW'
        body[5] = 'w.rXrXr.W'
    if up:
        body[1:4] = ['wRxRxRxRW', 'wRxRxRxRW', 'wRxRxRxRW']
    return spr(im, body, lg, x, y + 1)


def pts(*segs):
    """The pixels of a polyline through the given points."""
    out = []
    for (x0, y0), (x1, y1) in zip(segs, segs[1:]):
        for p in sk.line(x0, y0, x1, y1):
            if p not in out:
                out.append(p)
    return out


def profile_chair(stripe, s=1.0):
    """A deckchair from the side, facing right: {(x, y): colour}. s scales it (face 1, art about 1.3)."""
    wood, wood_d = '#A8743E', '#6A4428'
    sc = lambda p: (round(p[0] * s), round(p[1] * s))
    out = {}
    for p in pts(*map(sc, [(1, 0), (3, 5), (5, 10)])):           # the back frame, leaning back
        out[p] = wood_d
    for p in pts(*map(sc, [(10, 5), (9, 10)])):                   # the front legs
        out[p] = wood
    for p in pts(*map(sc, [(3, 7), (10, 5)])):                    # the seat rail
        out[p] = wood
    for p in pts(*map(sc, [(2, 0), (4, 4), (6, 6), (8, 6), (10, 4)])):     # the canvas, sagging
        out[p] = stripe
    for p in pts(*map(sc, [(2, 1), (4, 5), (6, 7), (8, 7), (10, 5)])):
        out.setdefault(p, mix(stripe, '#000000', .3))
    return out


def sitter(look, s=1.0, head=(0, 0)):
    """A person lying back in the chair, facing right: {(x, y): colour}. look: dict of hair, skin, shirt,
    trousers, shoe colours; head: where the head turns, as an offset."""
    sc = lambda p: (round(p[0] * s), round(p[1] * s))
    out = {}
    for p in pts(*map(sc, [(4, 3), (6, 5)])):                     # the torso
        out[p] = look['shirt']
        out[(p[0] + 1, p[1])] = look['shirt']
        out[(p[0], p[1] - 1)] = look['shirt']
    for p in pts(*map(sc, [(7, 5), (9, 3)])):                     # the thigh up to the knee
        out[p] = look['legs']
        out[(p[0], p[1] + 1)] = look['legs_d']
    for p in pts(*map(sc, [(10, 3), (11, 8)])):                   # the shin
        out[p] = look['legs']
    out[sc((11, 9))] = out[sc((12, 9))] = look['shoe']
    hx_, hy = sc((3.5, 1))
    hx_, hy = hx_ + head[0], hy + head[1]
    for dx, dy, c in ((0, -1, 'hair'), (1, -1, 'hair'), (-1, 0, 'hair'), (0, 0, 'skin'), (1, 0, 'skin'),
                      (0, 1, 'skin'), (1, 1, 'skin_d'), (-1, -1, None)):
        if c:
            out[(hx_ + dx, hy + dy)] = look[c]
    return out


def newspaper_man(im, art):
    """Lying back in a deckchair, facing the band, a newspaper tented over his face."""
    look = dict(hair='#8A847C', skin='#E8B48E', skin_d='#B07A5A', shirt='#E8704A', legs='#C8B8A0',
                legs_d='#9A8A74', shoe='#2A2020')
    x, y = (0, 51) if not art else (0, 47)
    px = profile_chair('#3C6EC8')
    px.update(sitter(look))
    paper = {(3, -2): 'P', (4, -2): 'P', (2, -1): 'P', (3, -1): 'q', (4, -1): 'P', (5, -1): 'p',
             (2, 0): 'p', (3, 0): 'P', (4, 0): 'q', (5, 0): 'P', (6, 0): 'p', (5, 1): 'p'}
    for p, c in paper.items():
        px[p] = {'P': '#FAF8F0', 'p': '#CFCAC0', 'q': '#8C8880'}[c]
    for (dx, dy), c in px.items():
        put(im, x + dx, y + dy, col(c))
    return im


LISTENER = {False: (47, 51), True: (49, 47)}


def ice_cream_listener(im, t, art, scoop=True, look_at=0):
    """A listener in a deckchair facing the band, holding up a big strawberry ice cream."""
    look = dict(hair='#3A2418', skin='#C88A62', skin_d='#9A603E', shirt='#F0C838', legs='#2E5E9A',
                legs_d='#1E3E6A', shoe='#2A2020')
    x, y = LISTENER[art]
    px = profile_chair('#D8323C')
    px.update(sitter(look, head={'down': (0, 1), 'up': (-1, -1)}.get(look_at, (0, 0))))
    # the arm up to the cone, the cone, the scoop
    for p in ((6, 3), (7, 2)):
        px[p] = '#E0B03A'
    px[(8, 1)] = look['skin']
    px[(8, 0)] = '#C88A4A'
    px[(8, -1)] = '#E0A860'
    if scoop:
        for p, c in (((7, -2), '#F48CAC'), ((8, -2), '#FFC8D8'), ((9, -2), '#E8789C'), ((8, -3), '#F48CAC'),
                     ((7, -3), '#F48CAC'), ((9, -3), '#D06088')):
            px[p] = c
    w = 13
    for (dx, dy), c in px.items():
        put(im, x + w - 1 - dx, y + dy, col(c))
    return im


CART = {False: (53, 36), True: (54, 29)}


def cart(im, t, art):
    """An ice cream cart with a striped canopy and its vendor, by the railing."""
    lg = {'p': '#F48CAC', 'x': '#FFF8EE', 'X': '#E0D6C6', 'm': '#74D2AE', 'M': '#3A9A7E', 'K': '#2A2A34',
          'k': '#5A5A66', 'v': '#FFFFFF', 's': '#E8B48E', 'S': '#B07A5A', 'g': '#C0C4CC', 'h': '#6A4A30'}
    rows = ['..xpxpxpx.',
            '.pxpxpxpxp',
            '.P.P.P.P.P',
            '.g......g.',
            '.g.vvv..g.',
            '.g.sss..g.',
            '.g.sSs..g.',
            'XxxxxxxxxX',
            'XmmmmmmmmX',
            'XxxxxxxxxX',
            'XxxxxxxxxX',
            '.Xxxxxxx..',
            '..kKk..K..',
            '..KkK.....']
    lg['P'] = '#C86888'
    x, y = CART[art]
    return spr(im, rows, lg, x, y)


# ---- the story: the gull, the ice cream, the vendor, the lady who stands to look



def perch_at(art, row):
    """Where the gull stands on the roof's right shoulder: its feet on row `row`, inside the roof's edge."""
    g = G[art]
    edge = g['cx'] + roof_w(g, row)
    return int(math.floor(edge)) - 5, row - 4


PERCH_AT = {False: perch_at(False, 33), True: perch_at(True, 18)}
FLIGHT = {   # step: (pose, x, y, carries the scoop, faces left)
    False: {14: ('up', 37, 28, 0, 0), 15: ('glide', 39, 33, 0, 0), 16: ('glide', 41, 37, 0, 0),
            17: ('down', 42, 41, 0, 0), 18: ('up', 43, 42, 0, 0), 19: ('up', 43, 43, 1, 0),
            20: ('down', 47, 41, 1, 0), 21: ('up', 51, 37, 1, 0), 22: ('down', 55, 34, 1, 0),
            23: ('up', 59, 30, 1, 0),
            25: ('glide', 62, 22, 0, 1), 26: ('glide', 56, 26, 0, 1), 27: ('down', 48, 28, 0, 1),
            28: ('up', 41, 28, 0, 1)},
    True: {14: ('up', 38, 12, 0, 0), 15: ('glide', 40, 18, 0, 0), 16: ('glide', 42, 23, 0, 0),
           17: ('down', 43, 29, 0, 0), 18: ('up', 44, 36, 0, 0), 19: ('up', 45, 41, 1, 0),
           20: ('down', 48, 37, 1, 0), 21: ('up', 52, 32, 1, 0), 22: ('down', 56, 27, 1, 0),
           23: ('up', 60, 22, 1, 0),
           25: ('glide', 62, 3, 0, 1), 26: ('glide', 55, 5, 0, 1), 27: ('down', 48, 7, 0, 1),
           28: ('up', 41, 11, 0, 1)},
}
PERCH_UP = ['G...G.',
            '.G.ww.',
            '..wwwy',
            'gggwV.',
            'KGggv.',
            '..o.o.']


def gull_spr(im, rows, x0, y0, flip=False):
    """A gull with a soft grey edge where it crosses something pale, so it never melts into white paint."""
    w = max(len(r) for r in rows)
    cells = {(x0 + (w - 1 - i if flip else i), y0 + j) for j, r in enumerate(rows) for i, ch in enumerate(r)
             if ch in GULL}
    for x, y in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if q not in cells and 0 <= q[0] < N and 28 <= q[1] < N and im[q[1], q[0]].mean() > .72:
                put(im, *q, col('#7A8898'), .7)
    return spr(im, rows, GULL, x0, y0, flip)


def scoop_on_cone(t):
    return t < 19 or t >= 28


def listener_look(t):
    return 'down' if 20 <= t < 23 else ('up' if 23 <= t < 28 else None)


def gull(im, t, art):
    px, py = PERCH_AT[art]
    if t < 13 or t >= 30:
        return gull_spr(im, PERCH, px, py)
    if t == 13 or t == 29:
        return gull_spr(im, PERCH_UP, px, py - 1, flip=(t == 29))
    if t in FLIGHT[art]:
        pose, x, y, carry, left = FLIGHT[art][t]
        rows = FLY[pose]
        im = gull_spr(im, rows, x, y, flip=bool(left))
        if carry:                                          # the stolen scoop in its beak
            j = next(j for j, r in enumerate(rows) if 'y' in r)
            i = rows[j].index('y')
            put(im, x + i + 1, y + j, col('#F48CAC'))
            put(im, x + i + 1, y + j + 1, col('#E8789C'))
    return im


def sails(im, art):
    g = G[art]
    h = g['horizon']
    spots = [(52, 0), (58, 1)] if not art else [(44, 0), (52, 1), (24, 0)]
    for x, kind in spots:
        rows = ['.x.', '.xX', 'xxX', 'kkk'] if kind == 0 else ['x..', 'xX.', 'xxX', 'kkk']
        im = spr(im, rows, {'x': '#FFFFFF', 'X': '#D4E2EC', 'k': '#2A4C78'}, x, h - 3)
    return im


def child_and_dog(im, t, art):
    """In the art version: a child with a red balloon on a string, and a small brown dog beside her."""
    if not art:
        return im
    bob = 1 if (t // 4) % 2 else 0
    x, y = 11, 52
    lg = {'h': '#2A1C18', 'H': '#4A3020', 's': '#A86A44', 'S': '#7A4A2C', 'd': '#F0A030', 'D': '#C07818',
          'l': '#3C6EC8', 'k': '#2A2020', 'r': '#E0303C', 'R': '#A01C28', 'q': '#FF9AA0', 'n': '#E8E0D0'}
    kid = ['.hhh.',
           'hhssh',
           '.sSs.',
           'dddd.',
           'ddddd',
           'dddds',
           '.DDD.',
           '.s.s.',
           '.k.k.']
    im = spr(im, kid, lg, x, y + 1)
    # the string, from her raised hand up to the balloon
    for j in range(7):
        put(im, x + 5 + (j // 4), y + 4 - j - bob * (j > 4), col('#F4F0E8'), .9)
    balloon = ['.rr.', 'rqrr', 'rrrR', 'rrRR', '.RR.', '..R.']
    im = spr(im, balloon, lg, x + 4, y - 9 - bob)
    # the dog: brown head, cream muzzle, a tail that wags
    dog = ['..........', '.bb.......', 'bbbn......', 'bbbbbbbb..', '.bbbbbbbb.', '.b.b..b.b.']
    lgd = {'b': '#8A5A34', 'n': '#E8D8B8', 'B': '#5A3A20'}
    dx, dy = 1, 57
    im = spr(im, dog, lgd, dx, dy)
    put(im, dx + 1, dy + 2, col('#1A1010'))
    tail = (dx + 8, dy + 2) if (t // 2) % 2 else (dx + 9, dy + 3)
    put(im, *tail, col('#8A5A34'))
    return im


def front_row(im, t, art):
    if art:
        spots = [(19, 56, '#D8323C', ('#5A3A24', '#3A2418'), False), (30, 57, '#3C6EC8', ('#C8C2BA', '#8A847C'), False),
                 (41, 56, '#D8323C', ('#2A1C18', '#140C0C'), True)]
    else:
        spots = [(15, 56, '#D8323C', ('#5A3A24', '#3A2418'), False), (27, 57, '#3C6EC8', ('#C8C2BA', '#8A847C'), False),
                 (39, 56, '#D8323C', ('#2A1C18', '#140C0C'), True)]
    for n, (x, y, c, hair, hat) in enumerate(spots):
        nod = 1 if n < 2 and (t // 2 + n) % 4 == 1 else 0
        if hat:
            up = 3 if 19 <= t < 25 else 0
            im = chair_back(im, x, y, c, hair, hat, up=up, sag=0 if up else 1)
        else:
            im = chair_back(im, x, y, c, hair, hat, sag=nod)        # a nod: the head dips into the canvas
    return im


def frame(k, art):
    t = tau(k)
    im = sky(art)
    im = clouds(im, art)
    im = sea(im, art, t)
    im = sparkles(im, art, t)
    im = sails(im, art)
    im = pier(im, art)
    im = far_gulls(im, t, art)
    im = sea_wall(im, art)
    im = cart(im, t, art)
    im = band(im, t, art)
    im = bandstand(im, art)
    im = newspaper_man(im, art)
    im = ice_cream_listener(im, t, art, scoop=scoop_on_cone(t), look_at=listener_look(t))
    im = vendor_arm(im, t, art)
    im = child_and_dog(im, t, art)
    im = front_row(im, t, art)
    im = gull(im, t, art)
    return {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}


def vendor_arm(im, t, art):
    """The vendor leans over the counter with a fresh scoop and tops up the empty cone."""
    if not 26 <= t < 30:
        return im
    lx, ly = LISTENER[art]
    cone = (lx + 12 - 8, ly - 2)                  # where the scoop sits
    vx, vy = CART[art][0] + 4, CART[art][1] + 7   # the vendor's shoulder at the counter
    reach = {26: .45, 27: 1.0, 28: 1.0, 29: .45}[t]
    hx_, hy_ = vx + (cone[0] + 2 - vx) * reach, vy + (cone[1] - 2 - vy) * reach
    hx_, hy_ = round(hx_), round(hy_)
    for p in sk.line(vx, vy, hx_, hy_):
        put(im, *p, col('#2A3A78'))
    put(im, hx_, hy_, col('#E8B48E'))
    if t in (26, 27):     # the scoop held out in the server, before it drops onto the cone
        for dx, dy, c in ((-1, 1, '#F48CAC'), (0, 1, '#FFC8D8'), (-1, 2, '#E8789C'), (0, 2, '#F48CAC')):
            put(im, hx_ + dx, hy_ + dy, col(c))
    return im


def frames(art):
    return [frame(k, art) for k in range(FRAMES)]


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(30)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: frames(art) for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


# frame 0, the band in full swing, the gull taking off, the swoop, the theft, the empty cone, the look up,
# the vendor's top-up, the new gull landing
MOMENTS = (0, 12, 21, 27, 30, 36, 40, 43)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT, keep=KEEP,
                                 background={"gradient": [SKY[0][1], SKY[2][1]]}, skies={'the midday sky': SKY})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
