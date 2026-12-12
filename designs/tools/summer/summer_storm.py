"""summer-storm: Summer Storm, a spare of Summer Begins. The view from a farmhouse porch in the last light: a huge
thunderhead stands over an endless cornfield, its top still gold and peach, its belly slate and violet, with a grey
curtain of rain under it. Below it the corn glows yellow-green. The porch frames it: a white post and rail, a fern
hanging from the roof's edge, a glass of iced tea, and a swing on two chains, where a grandmother and her grandchild
sit in one quilt with their backs to us.

The story, once a loop: the swing rocks, slowly. A wave of wind runs through the corn towards the house. The cloud
glows from inside; the child points, then a thin far bolt shows, and the child counts one, two, three on the fingers
of one hand while the two look at each other. The rain comes over the field, drops fall past the roof's edge, the
fern sways, and the grandmother pulls the quilt up round them both. The rain thins, a line of gold comes back under
the cloud, the quilt settles, and all is as it was.

The lightning never flashes. Each glow takes seven frames to swell and eight to fade, in one part of the cloud, and the
bolt is a few pixels that fade in and out. The art version has the whole cloud. On the face we are further in under
it: its even slate belly is behind the clock, a gap at the top right shows its lit edge, and the glows stay below."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summer_kit as sk  # noqa: E402
from summer_kit import N, ease, mix, noise, stops_colour  # noqa: E402

SLUG = 'summer-storm'
META = {"title": "Summer Storm", "category": "nature",
        "description": "A thunderhead rolls over a glowing cornfield, seen from a porch swing under one warm quilt. "
                       "#storm #summer #pixelart"}

INK = '#1E1430'
HORIZON = 40                                                # the field's first row
RAIL = 52

# ---- when things happen
WAVE = (3, 19)                                              # the wind's wave sets out, and has passed the house
POINT, COUNT, DOWN = 10, 22, 30                             # the child points, counts, and the hand goes in again
RAIN, HERE, THIN, GONE = 25, 33, 38, 46                     # the rain sets out, is here, thins, is far off again
PULL, SNUG, SETTLE = 34, 36, 44                             # the quilt: halfway up, right up, down again


def rain(k):
    """How near the rain is, from 0 (a far curtain) to 1 (on the porch roof)."""
    return sk.swell(k, RAIN, HERE, THIN, GONE)


# ---- the cloud

CLOUD = ['#1F2644', '#272F52', '#323A61', '#414470', '#565082', '#77608F', '#A27396', '#D28A8C', '#F2A97C',
         '#FFCB84', '#FFEBB4']
LILAC = '#DCD0FF'
SUN = (.5, -.86)                                           # where the late light comes from: high on the right

# The thunderhead's billows, from the back to the front: middle, half width, half height. A flat anvil spreads over a
# column with a waist: a cone of billows would be a mountain.
TOWER = [(54, 9.5, 8, 2.6), (47, 8.5, 8, 3.6), (11, 10.5, 7, 2.5), (17, 9, 7, 3.6), (38, 8.5, 7, 4.5), (26, 8.5, 8, 5),
         (21, 15, 5, 4.5), (42, 15, 5.5, 4.5), (32, 15, 7.5, 6.5), (18, 21, 6, 5.5), (45, 21, 6, 5.5), (28, 23, 7, 6),
         (38, 24, 6.5, 6), (9, 26, 6.5, 5.5), (54, 25.5, 7, 5.5), (62, 28, 6, 5), (2, 29, 6, 5), (19, 29, 7, 5.5),
         (46, 29, 7, 5.5), (32, 30.5, 7.5, 5.5), (10, 32.5, 6, 4), (56, 33, 7, 4), (23, 34, 6, 3), (42, 34, 6, 3)]
BELLY = [(8, 28, 8, 5), (40, 28, 9, 5), (24, 28.5, 9, 5), (55, 28, 8, 5), (15, 32, 7, 4), (49, 32, 7, 4), (32, 32.5, 7, 4),
         (62, 32, 6, 4), (2, 33, 6, 3.4), (24, 34.5, 5, 2.4), (41, 34.5, 5, 2.2)]
GAP = [(49, 3, 6, 6), (52, 10, 6.5, 5.5), (55, 17, 6.5, 5.5), (59, 24, 7, 5.5)]     # the face's lit edge


def puff_shades(puffs):
    """{pixel: (how far it turns to the light, its billow's middle)} over every billow, the last on top. Small round
    heads stand behind each billow's sunny edge, so that the outline is a cauliflower's."""
    heads = []
    for i, (cx, cy, rx, ry) in enumerate(puffs):
        small = []
        for j in range(3):
            a = -2.3 + j * .85 + .4 * noise(i, j, 3)
            q = .36 + .12 * noise(i, j, 5)
            small.append((cx + math.cos(a) * rx * .84, cy + math.sin(a) * ry * .84, ry * q * 1.4, ry * q * 1.1, (cx, cy)))
        heads += small + [(cx, cy, rx, ry, (cx, cy))]
    out = {}
    for cx, cy, rx, ry, mid in heads:
        for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
            for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1):
                dx, dy = (x - cx) / rx, (y - cy) / ry
                if dx * dx + dy * dy <= 1 and 0 <= x < N and 0 <= y < HORIZON - 4:
                    d = math.hypot(dx - .6 * SUN[0], dy - .6 * SUN[1])
                    out[(x, y)] = (1.0 if d < .58 else .4 if d < .88 else -.25 if d < 1.22 else -.9, mid)
    return out


def base_row(x):
    """The cloud's flat under side, with a few ragged tags hanging from it."""
    return 34 + (x % 23 in (3, 4, 5, 6)) + (x % 17 in (9, 10)) - (x % 19 in (13, 14, 15))


SHADES = {True: puff_shades(TOWER), False: puff_shades(BELLY)}
GAP_SHADES = puff_shades(GAP)
SKY = {True: [(0, '#2B4A86'), (12, '#4468A2'), (24, '#7C93BC'), (33, '#C9AFA8'), (36, '#FFD07C'), (39, '#FFE9A0')],
       False: [(0, '#4468A2'), (12, '#6F8ABA'), (24, '#B8A6B4'), (33, '#EBB48C'), (36, '#FFD07C'), (39, '#FFE9A0')]}
SLATE = [(0, '#262E50'), (14, '#2B3357'), (27, '#313960'), (36, '#313960')]


def step(v):
    return CLOUD[max(0, min(10, round(v)))]


def sky(art):
    """The sky and the cloud with no glow in it, and how each cloud pixel turns to the light."""
    f, shades = sk.ground(SKY[art]), {}
    for y in range(HORIZON):
        for x in range(N):
            if y > base_row(x):
                continue
            got = SHADES[art].get((x, y))
            if art:
                if got is None:
                    continue
                s, (_, high) = got
                low = min(1, max(0, (high - 8) / 23)) ** .85
                v = 8.4 - 7.0 * low + (1.7 - .25 * low) * s + (14 - y) * .06 * (1 - low)
                f[(x, y)] = step(v)
            else:
                s, v = got[0] if got else 0, None
                f[(x, y)] = stops_colour(SLATE, y)
                under = ease((y - 24 - 1.5 * math.sin(x / 5)) / 5)
                if under > 0:
                    f[(x, y)] = mix(f[(x, y)], step(2.1 + 1.5 * s), round(under * 4) / 4)
                if x > 44 and y < 28:
                    g = GAP_SHADES.get((x, y))
                    if g is None and x > 49 + y * .4:
                        f[(x, y)] = stops_colour(SKY[False], y)
                        continue
                    if g is not None:                       # its lit billows sink into the slate towards the clock
                        s = g[0]
                        lit = ease((x - 45 - y * .33) / 9)
                        if lit > .12:
                            f[(x, y)] = step(1.6 + lit * (5.4 + 1.8 * s))
            shades[(x, y)] = s, got[1] if got else (x, y)
    return f, shades


SKIES = {art: sky(art) for art in (True, False)}

# The glows: middle, reach, strength, and (up, full, down, rest)
GLOWS = {True: [((21, 24), 12, 1, (4, 11, 12, 20)), ((40, 23), 13, 1, (17, 24, 25, 33)),
                ((28, 29), 10, .7, (31, 38, 38, 45))],
         False: [((17, 32), 12, 1, (4, 11, 12, 20)), ((38, 32), 13, .95, (17, 24, 25, 33)),
                 ((25, 32), 10, .7, (31, 38, 38, 45))]}


def glow(k, art):
    """The cloud's pixels that lightning inside it lights: violet, then lilac, with the folds still there."""
    out = {}
    f, shades = SKIES[art]
    for (cx, cy), reach, strong, when in GLOWS[art]:
        a = strong * sk.swell(k, *when)
        if a <= 0:
            continue
        for (x, y), (s, (mx, my)) in shades.items():
            if not art and sk.near_calm(x, y):
                continue
            d = .3 * math.hypot(x - cx, y - cy) + .7 * math.hypot(mx - cx, my - cy)     # whole billows light up
            g = a * max(0, 1 - (d / reach) ** 2) * (.66 + .34 * s)
            g *= ease((y - 9) / 10) if art else ease((y - 26) / 3)
            g = round(g * 8) / 8
            if g > 0:
                out[(x, y)] = mix(mix(f[(x, y)], '#7A62B4', min(1, g * 1.5)), LILAC, g * .85)
    return out


# ---- the land

def far_things():
    """A red barn and one round tree, far off under the light."""
    out = {}
    for x in range(N):
        out[(x, HORIZON - 1)] = '#5C6E3C' if x % 7 < 5 else '#74823E'
    out.update(sk.rect(30, 37, 35, 39, '#B8382E'))
    out.update(sk.rect(30, 36, 35, 36, '#F0E0D0'))
    out.update(sk.rect(31, 35, 34, 35, '#A89CA8'))
    out.update(sk.rect(32, 38, 33, 39, '#5C1C28'))
    out.update({q: '#3E5A34' for q in sk.disc(39, 37, 4)})
    out[(38, 36)] = out[(39, 36)] = '#6C8440'
    return out


FAR = far_things()
CORN = ['#2C5A28', '#47791F', '#6C981E', '#98BA24', '#C4D930', '#E6EC48', '#FBF884', '#FFFFC0']


def wind(x, y, k):
    """The wind's wave at a pixel, 0 to 1: a band that sets out at the horizon and widens as it nears."""
    u = (k // 2 * 2 - WAVE[0]) / (WAVE[1] - WAVE[0])
    if not 0 <= u <= 1:
        return 0.0
    at = HORIZON - 3 + 34 * u ** 1.25
    wide = 2.6 + (y - HORIZON) * .30
    d = (y + 1.2 * math.sin(x / 7 + 1) - at) / wide
    return math.cos(d * math.pi / 2) ** 2 if abs(d) < 1 else 0.0


def field(k):
    """Corn to the horizon: rows that run towards it, then the nearest plants with leaves and tassels."""
    out = {}
    for y in range(HORIZON, N):
        near = (y - HORIZON + 1.2)
        for x in range(N):
            w = wind(x, y, k)
            lean = 1 if w > .45 and y > 45 else 0
            u = (x - lean - 25) / near * 1.45
            row = u - math.floor(u)
            v = 5.3 - .10 * near + min(1.25, near * .13) * math.cos(2 * math.pi * row)
            if y > 46:                                      # leaves
                v += (noise(math.floor(u * 3), y // 2, 11) - .5) * 1.2
            out[(x, y)] = CORN[max(0, min(7, round(v + 1.9 * w)))]
    return out


PLANT = ['.....y...',
         '...y.y...',
         '...yoy.y.',
         '....oy...',
         '....s....',
         '.ll.s....',
         'l.dds.ll.',
         'd...sld.l',
         '....sd..d',
         '.ll.s....',
         'l.dds....']


def near_corn(k):
    """Three plants taller than the rest, over the rail: a straw tassel and arching leaves. Their tops lean while the
    wave passes."""
    out = {}
    for x, y, flip in ((19, 42, False), (28, 44, True), (6, 45, False)):
        px = sk.sprite(PLANT, {'y': '#E8A440', 'o': '#B06C2C', 'l': '#5C9424', 'd': '#356A22', 's': '#47791F'})
        px = sk.mirror(px, 9) if flip else px
        b = 1 if wind(x, y + 4, k) > .4 else 0
        out.update({(x + i + (b if j < 5 else 0), y + j): c for (i, j), c in px.items()})
    return out


def veil(x, y, k):
    """How much the rain hides at a pixel, 0 to 1: a far curtain at the left, then over the whole field."""
    p = rain(k)
    if y <= base_row(x) - 2:
        return 0.0
    side = 23 + 48 * p - (y - 33) * .5                      # its right edge leans with the wind
    down = HORIZON + 1.5 + 15 * p
    a = ease((side - x) / 6) * ease((down - y) / (2 + 9 * p) + .4)
    streak = .86 + .14 * math.sin((x + y * .45) * 1.3) * math.cos((x + y * .45) * .47)
    return (.92 if y < HORIZON else .62) * a * streak


def veiled(f, k, art):
    for y in range(30, N):
        for x in range(N):
            a = round(veil(x, y, k) * 12) / 12
            if a > 0:
                f[(x, y)] = mix(f[(x, y)], '#566088' if y < HORIZON else '#5F7C86', a)


BOLT = [(15, 33), (14, 34), (14, 35), (15, 36), (14, 37), (13, 38), (13, 39)]


def bolt(k):
    """One thin far bolt, in front of the rain's far curtain: in over three frames, held, out over four."""
    return {20: .3, 21: .65, 22: 1, 23: 1, 24: 1, 25: .75, 26: .5, 27: .25}.get(k, 0)


# ---- the porch

def roof():
    out = {}
    for x in range(N):
        out[(x, 0)], out[(x, 1)], out[(x, 2)] = '#F4E8DA', '#D2C2C4', '#75688A'
    return out


def rail():
    out = {}
    for x in range(6, N, 6):                                # balusters, shaded: the light is behind them
        for y in range(RAIL + 2, N):
            out[(x, y)], out[(x + 1, y)] = '#D8CACA', '#9C8EA8'
    for x in range(N):
        out[(x, RAIL - 1)], out[(x, RAIL)], out[(x, RAIL + 1)] = '#FFF6E4', '#D8CACA', '#75688A'
    return out


def post():
    out = {}
    for y in range(2, N):
        for x, c in enumerate(('#9C8EA8', '#C4B6C0', '#E4D8D0', '#FFF6E4', '#75688A')):
            out[(x, y)] = c
    for x in range(5):
        out[(x, 3)] = mix(out[(x, 3)], '#75688A', .5)
    return out


def tea():
    """Iced tea on the rail: ice at the top, a slice of lemon on the rim."""
    rows = ['....yy',
            'w..Yyy',
            'wiiiYw',
            'wtiitw',
            'wTtttw',
            'wTtttw',
            '.ddd..']
    return sk.outlined(sk.sprite(rows, {'y': '#FFE058', 'Y': '#F0A820', 'w': '#EAF4F4', 'i': '#FFDCA0', 't': '#D87828',
                            'T': '#F4A040', 'd': '#8C4420'}, 12, RAIL - 8), '#4A3A50')


def fern(k):
    """A fern in a hanging pot, in front of the post. Its fronds move a pixel while the rain is here."""
    p = rain(k)
    sway = 0 if p < .35 else (1, 1, 0, 0, -1, -1, 0, 0)[(k - 26) // 2 % 8]
    out = {}
    cx, cy = 3, 9
    out.update({(cx, y): '#3A2A48' for y in range(3, cy - 1)})
    fronds = [(-5, 3), (-4, 7), (-2, 9), (1, 10), (3, 8), (5, 6), (6, 2), (4, -2), (-3, -2), (1, -3)]
    for i, (ex, ey) in enumerate(fronds):
        s = sway if ey > 1 else 0
        line = sk.curve([(cx, cy), (cx + ex * .55, cy - 1.5 + min(0, ey) * .4), (cx + ex + s, cy + ey)], 8)
        for j, (x, y) in enumerate(line):
            q = (round(x), round(y))
            c = ('#1E4A34', '#2F6E38', '#57983C')[(i + (j > 9)) % 3]
            out[q] = c
            if j > 4:
                out[(q[0], q[1] + 1)] = '#1E4A34' if i % 2 else '#2F6E38'
    out.update(sk.rect(cx - 2, cy, cx + 2, cy + 2, '#B4603C'))
    out.update(sk.rect(cx - 2, cy, cx + 2, cy, '#E08C54'))
    return {q: c for q, c in out.items() if q[0] < 10}


# ---- the two on the swing, seen from behind

SKIN, SHADE, CHEEK, EYE = '#C88A5C', '#96593C', '#DE7A5C', '#241018'
HAIR = {'h': '#6E4032', 'H': '#A86C4A', 'd': '#42242A', 'f': SKIN, 's': SHADE, 'e': EYE, 'c': CHEEK, 'm': '#8C2E34',
        'r': '#FF7C9C'}
SILVER = {'h': '#C6C2D2', 'H': '#FFF6E0', 'd': '#8E88A8', 'f': SKIN, 's': SHADE, 'e': EYE, 'c': CHEEK, 'm': '#8C2E34'}
CHILD = {'back': ['..hhhhh..',
                  '.hhhdHHH.',
                  'hhhhdhHHh',
                  'hhhhdhhHh',
                  'hhhhdhhhh',
                  'hhhhdhhhh',
                  'dhhhdhhhd',
                  '.dhhdhhd.'],
         'turned': ['..hhhhh..',
                    '.hhhhhHH.',
                    'hhhhhhHHh',
                    'hhhfeffef',
                    'hhhfeffef',
                    'hhhcffffc',
                    'dhhfmffmf',
                    '.ddffmmf.']}
GRAN = {'back': ['...hHH...',
                 '..hhhHH..',
                 '...ddd...',
                 '..hhhHH..',
                 '.hhhhhHH.',
                 'hhhhhhhHH',
                 'hhhhhhhhH',
                 'fhhhhhhhf',
                 'shhhhhhhs',
                 '.dhhhhhd.',
                 '...fff...'],
        'turned': ['...hHH...',
                   '..hhhHH..',
                   '...ddd...',
                   '..hhhHH..',
                   '.hhhhhHH.',
                   'feffefhHH',
                   'feffefhhH',
                   'cffffchhh',
                   'fmffmfhhd',
                   '.fmmffhd.',
                   '..fffsd..']}
PATCH = ['#E2574C', '#FFE9C4', '#3F7FA8', '#F2B23C', '#FFE9C4', '#8C4C8C']
WOOD, WOOD_LIT, WOOD_DARK = '#A8643C', '#DC9C60', '#5E3034'


def rock(k):
    """Where the swing hangs: forward, back and level again, each held six frames."""
    return ((0, 0), (-1, -1), (0, 0), (1, 0))[(k + 2) % 24 // 6]


def chains(k, art):
    """Two chains, dark and light links by turns. Above the swing's arms only the lower part moves."""
    dx, dy = rock(k)
    out = {}
    for top, foot in ((46, 41), (61, 62)):
        for y in range(3, 51 + dy):
            t = (y - 3) / 48
            x = round(top + (foot - top) * t + (dx if y > 38 else 0))
            dim = 0 if art or top > 50 else 1 - ease((y - 25) / 8)      # beside the clock
            out[(x, y)] = mix(*(('#B4A8BC', '#5E587E') if y % 3 else ('#6C6284', '#484468')), dim)
    return out


def swing(k):
    """The bench, the two heads, the quilt and the hand that points and counts. Returns (pixels, worth)."""
    e = k // 2 * 2
    snug = 3 if SNUG <= e < SETTLE else 1 if PULL <= e < SNUG or e == SETTLE else 0
    together = COUNT <= e < PULL
    close = 1 if snug else 0
    out, worth = {}, {}
    bench = {}
    for y in range(49, 60):                                 # a rail, spindles, and the seat's edge
        for x in range(41, 64):
            if y in (49, 50) or y > 57:
                bench[(x, y)] = WOOD_LIT if y in (49, 58) else WOOD
            elif x in (41, 42, 62, 63) or x % 3:
                bench[(x, y)] = WOOD_DARK if x % 3 == 2 else WOOD
            else:
                bench[(x, y)] = INK
    out.update(sk.outlined(bench, INK))

    quilt = {}
    top_c, top_g = 49 - snug, 47 - snug
    for x in range(42, 63):
        dc, dg = abs(x - 47.0), abs(x - 57.0)
        t = min(top_c + max(0, dc - 2.6) ** 1.7 * .42, top_g + max(0, dg - 2.8) ** 1.7 * .36)
        for y in range(math.ceil(t), 54 + (x % 4 < 2)):
            i, j = (x - 42) // 3, (y + snug - 44) // 3
            c = PATCH[(i + 2 * j) % 6]
            if y < t + 1:
                c = mix(c, '#FFF4D0', .45)
            elif x > 60 or x < 44:
                c = mix(c, '#3A2050', .25)
            quilt[(x, y)] = c
    heads = {}
    for who, look, x0, y0 in ((GRAN, SILVER, 53 - close, 35), (CHILD, HAIR, 43 + close, 40)):
        hd = sk.sprite(who['turned' if together else 'back'], look, x0, y0)
        heads.update(sk.outlined(hd, INK))
        worth.update({q: sk.EYES if c == EYE else sk.HEAD for q, c in hd.items()})
    out.update(heads)
    out.update(sk.outlined(quilt, INK))
    for q in quilt:
        worth.pop(q, None)

    plaits = {}                                             # the child's, over the quilt, tied with pink
    for px, n in ((43, 5),) if together else ((51, 5),) if snug else ((43, 5), (50, 5)):
        for i in range(n):
            plaits.update({(px + j, 46 + i): HAIR['H' if (i + j) % 2 else 'h'] for j in (0, 1)})
        plaits[(px, 46 + n)] = plaits[(px + 1, 46 + n)] = HAIR['r']
    out.update(sk.outlined(plaits, INK))

    arm = {}
    if POINT <= e < COUNT:
        arm.update(sk.thick([(45, 51), (39, 45)], '#F4F0F4', 2.6))
        arm.update({q: SKIN for q in [(38, 44), (39, 44), (38, 43), (37, 43), (39, 43), (36, 42), (35, 41)]})
    elif COUNT <= e < DOWN:
        arm.update(sk.thick([(44, 53), (37, 51)], '#F4F0F4', 2.6))
        arm.update(sk.rect(34, 46, 38, 48, SKIN))
        arm.update({(36, 46 + 2 * (e >= COUNT + 2)): SHADE, (36, 47): SHADE, (36, 49): SKIN, (37, 49): SKIN})
        for x in ((38,), (36, 38), (34, 36, 38))[(e - COUNT) // 2 if e < COUNT + 4 else 2]:
            arm.update({(x, y): SKIN for y in range(42 + (x == 34), 46)})
    arm = sk.outlined({(round(x), round(y)): c for (x, y), c in arm.items()}, INK) if arm else {}
    out.update(arm)
    if snug:                                                # her hand, round the child, holds the quilt's edge up
        y = 51 - snug
        out.update({(44, y): SKIN, (45, y): SKIN, (46, y): SKIN, (44, y + 1): SKIN, (45, y + 1): SKIN, (46, y + 1): SHADE,
                    (44, y + 2): SHADE, (45, y + 2): SHADE})
    dx, dy = rock(k)
    for x, c in ((46, '#D85048'), (49, '#D85048'), (55, '#5C4C88'), (59, '#5C4C88')):   # four feet
        out.update(sk.rect(x, 61, x + 1, 61, SHADE if c[1] == 'D' else '#4C3A64'))
        out.update(sk.rect(x, 62, x + 1, 62, c))
    return sk.moved(out, dx, dy), sk.moved(worth, dx, dy)


# ---- the rain at the roof's edge

DROPS = [(8, 0, 0), (13, 3, 1), (17, 1, 0), (22, 5, 1), (26, 2, 0), (30, 0, 1), (34, 4, 1), (38, 1, 0), (44, 3, 1),
         (11, 7, 0), (20, 8, 1), (28, 9, 0), (36, 7, 1), (50, 2, 0), (55, 5, 1), (59, 1, 0), (53, 8, 1), (63, 4, 0),
         (15, 10, 0), (24, 11, 1), (40, 10, 1), (9, 11, 1), (57, 11, 0), (33, 12, 0)]


def drops(k, art):
    """{pixel: how much it lightens}: streaks of four pixels that fall past the roof's edge, each once a loop."""
    out = {}
    for x, late, far in DROPS:
        t = k - HERE + 2 - late * .8
        if t < 0:
            continue
        head = 3 + t * 6
        for i in range(5):
            y = round(head) - i
            if 3 <= y < RAIL - 1 and (art or not sk.near_calm(x, y)):
                out[(x, y)] = (.42 if far else .56) * (1 - i * .16)
    return out


def frame(k, art):
    f, _ = SKIES[art]
    f = dict(f)
    sk.lay(f, glow(k, art), FAR, field(k), near_corn(k))
    veiled(f, k, art)
    b = bolt(k)
    if b:
        for q in BOLT:
            f[q] = mix(f[q], '#F4ECFF', b)
    sk.lay(f, rail(), post(), fern(k), roof(), tea())
    sk.lay(f, chains(k, art))
    fig, worth = swing(k)
    for (x, y), a in drops(k, art).items():
        if (x, y) not in fig:
            f[(x, y)] = mix(f[(x, y)], '#D4DEF4', a)
    sk.lay(f, fig)
    return f, worth


KEYS = [0, 11, 18, 22, 27, 32, 38, 44]
KEEP = [c for _, c in SLATE] + [EYE, SKIN, LILAC]

if __name__ == '__main__':
    problems, code = sk.build(SLUG, frame, META, text='light', keep=KEEP)
    sk.review(SLUG, KEYS)
    sk.finish(problems, code)
