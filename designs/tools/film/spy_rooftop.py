"""spy-rooftop: Rooftop Rendezvous, the spy still of Film I: After Dark.

A wet city rooftop at night. Two men in overcoats and hats face each other in the middle,
before a low parapet and a skyline of dark buildings with chimney stacks and a few lit
windows. A wooden water tower stands on its legs at the left; at the right the next building
rises past the roof, with a radio mast on top and, in front of it, a searchlight
that turns all the way round once a loop. The roof's puddles hold the sky and the beam.

The searchlight is the one strong light, and its turn is the loop. It comes round from the far
side, reaches out across the city, swings down behind the two men (they stand black against
it, gloved, a soft rim of its light on hats and coats, their faces in the blue shade of the
brims but for cheek and chin), falls across the roof, flares as it looks straight at us, and
is gone for a moment. While it passes over them the left man hands the right one a briefcase:
it comes out from behind his coat, hanging by its handle from his hand, and goes away behind
the other's in the same way, so the hand-off can come round again. Their sleeves stay as dark
as their coats. Each man keeps his other hand in the side pocket of his coat, away from the
other man. As the light reaches them, the one lit window in the next building goes out. The
loop opens (START) on the light behind the men and the case between them.

On the face the beam keeps below the clock: it reaches out level, under the date. The art
version lifts it, so it sweeps down through the whole sky.

The beam is worked flat on the panel: a wedge from the lens in three nested bands, each
fading along its length (wedge()), behind the men; what stands on the roof takes it as a
lit edge (edges()), and the roof and parapet as a pool of light with the men's shadows in
it (shadowed()).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film_kit as fk  # noqa: E402
from film_kit import C, N, mix  # noqa: E402

SLUG = 'spy-rooftop'
FRAMES = 20
SPEED = 200
START = 9                  # the frame of the turn the loop opens on: the light on the men, the case between them
META = {"title": "Rooftop Rendezvous", "category": "creative",
        "description": "Two spies trade a briefcase on a city rooftop at night as a searchlight sweeps over them. "
                       "#spy #noir #pixelart"}

# ---- layout, in panel pixels

LENS = (56.0, 30.5)        # the searchlight's lens, where the beam starts
PARAPET_Y = 46             # the parapet's coping; its brick runs down to ROOF_Y - 1
ROOF_Y = 50                # the roof, from here down
HAT_Y = 33                 # the top of the men's hats
A_X, B_X = 14, 38          # the left column of each man's sprite
WALL_X = 56                # the next building, from here right
WALL_Y = 35                # its roof

# ---- colours: the night in steel blue, the light a cold white, two warm things (the
# briefcase and the window)

SKY = [(0, '#05060C'), (14, '#080C1C'), (26, '#0E1634'), (36, '#203064'), (46, '#425A9C')]
FAR, FAR_TOP = '#18244C', '#22305E'          # the far skyline, in haze
NEAR, NEAR_TOP = '#0B1024', '#1A2444'        # the nearer blocks
WARM, WARM_DIM, COOL = '#F2A450', '#8A5A34', '#7F96CC'      # lit windows
COPING, BRICK, BRICK_DARK = '#6C7CAC', '#3C2A3C', '#2A1E30'
TAR = [(50, '#2C3860'), (56, '#1C2542'), (63, '#0C101E')]
POOL = '#2E3F72'           # standing water, with the sky in it
BEAM, BEAM_CORE = '#A9BEF2', '#F4F8FF'
EDGE_LIT, EDGE_HALF, EDGE_DIM = '#F2F6FF', '#93A8DE', '#2F3D68'
EDGE_SOFT = '#59668E'      # the men's hats and coats


def rect(x0, y0, x1, y1):
    return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}


# ---- the searchlight's turn

def opened(seq):
    """A sequence over the loop, begun at START."""
    return seq[START:] + seq[:START]


# Which way it points, frame by frame: degrees round from pointing left (0) towards us (90),
# right (180) and away (270, or -90). It lingers over the city, whips past us and round the back.
TURN = [-48, -37, -27, -18, -11, -5, 0, 4, 8, 12, 17, 23, 31, 42, 60, 90, 140, 200, 248, 298]

TURN = opened(TURN)


def pointing(k, art):
    """The beam in frame k: (degrees below level on the panel, its reach in px, its strength
    0..1), or None when it points off to the right."""
    t = TURN[k] if TURN[k] < 180 else TURN[k] - 360
    if t >= 80 or t < -100:
        return None
    if t >= 0:
        down = math.degrees(math.atan2(math.sin(math.radians(t)) * 1.15, math.cos(math.radians(t))))
        ang = down - 9 * max(0.0, 1 - t / 14) if art else 1.5 + down * 0.98
        return ang, 78.0, 1.0
    if art:
        return -9 + t * 0.86, 78.0, 1.0 if t > -50 else 0.85
    return 1.5, max(14.0, 74.0 * math.cos(math.radians(t)) ** 0.8), 0.75 + 0.25 * math.cos(math.radians(t))


# The wedge's three bands: (how far out from its middle, its strength).
NEST = ((0.30, 0.95), (0.66, 0.56), (1.0, 0.26))


def wedge(ang, reach, strength, w0=1.6, spread=0.105):
    """{(x, y): 0..1}: a wedge of light from the lens pointing left, ang degrees below level,
    in nested bands that fade along its length; the steeper it comes down, the nearer us and
    so the wider."""
    spread += 0.34 * max(0.0, (ang - 22) / 60)
    th = math.radians(ang)
    dx, dy = -math.cos(th), math.sin(th)
    out = {}
    for y in range(N):
        for x in range(N):
            px, py = x + 0.5 - LENS[0], y + 0.5 - LENS[1]
            along = px * dx + py * dy
            if along <= 0:
                continue
            off = abs(-px * dy + py * dx) / (w0 + along * spread)
            for edge, s in NEST:
                if off < edge:
                    fade = max(0.0, 1 - along / reach) ** 0.7
                    out[(x, y)] = strength * s * fade
                    break
    return out


# ---- the city

# The skyline: (x0, x1, top row), far blocks in haze and nearer dark ones over them. It is
# low between the men, where the briefcase passes.
FAR_BLOCKS = [(0, 5, 34), (6, 11, 39), (12, 15, 36), (16, 22, 41), (23, 27, 38), (28, 33, 42),
              (34, 38, 40), (39, 44, 37), (45, 49, 34), (50, 55, 38)]
NEAR_BLOCKS = [(0, 12, 44), (13, 20, 44), (21, 25, 42), (36, 42, 43), (43, 50, 41), (51, 55, 43)]
WINDOWS = {(11, 43): WARM, (11, 45): WARM_DIM, (13, 38): WARM_DIM,
           (25, 40): WARM_DIM, (23, 44): WARM, (38, 45): WARM, (47, 36): WARM_DIM, (47, 38): WARM_DIM,
           (49, 43): WARM, (51, 40): COOL, (53, 45): WARM, (51, 45): WARM_DIM}


def city(v):
    """The skyline beyond the parapet."""
    for blocks, body, top_c in ((FAR_BLOCKS, FAR, FAR_TOP), (NEAR_BLOCKS, NEAR, NEAR_TOP)):
        for (x0, x1, top) in blocks:
            for (x, y) in rect(x0, top, x1, PARAPET_Y - 1):
                v.base.put(x, y, C(top_c if y == top else body))
    # chimney stacks on the nearer roofs
    for (x, top, foot) in ((22, 39, 41), (24, 40, 41), (45, 38, 40), (46, 38, 40)):
        for y in range(top, foot + 1):
            v.base.put(x, y, C(NEAR))
    for (x, y), c in WINDOWS.items():
        v.base.put(x, y, C(c))


def parapet(v):
    """The low brick wall along the back of the roof, a pale coping on it. Returns
    (coping, brick) pixels."""
    coping, brick = rect(0, PARAPET_Y, WALL_X - 1, PARAPET_Y), rect(0, PARAPET_Y + 1, WALL_X - 1, ROOF_Y - 1)
    for p in coping:
        v.base.put(*p, C(COPING))
    for (x, y) in brick:
        v.base.put(x, y, C(BRICK_DARK if y in (PARAPET_Y + 1, ROOF_Y - 1) else BRICK))
    return coping, brick


def roof(v):
    """The roof: tar, wet, paler toward the parapet. Returns its pixels."""
    px = rect(0, ROOF_Y, WALL_X - 1, N - 1)
    for (x, y) in px:
        v.base.put(x, y, C(fk.stops_colour(TAR, y)))
    return px


# ---- the water tower

def water_tower(v):
    """A wooden tank under a cone, iron hoops round it, on braced legs. Returns its pixels."""
    x0, x1, y0, y1 = 0, 9, 14, 28
    px = {}
    for i, y in enumerate(range(y0 - 6, y0)):            # the cone
        for x in range(x0, x1 + 1):
            if abs(x - 4.5) <= 0.6 + i * 0.95:
                px[(x, y)] = '#2A3350' if x - 4.5 > i * 0.95 - 1.2 else '#141A2E'
    shade = ['#1C1213', '#241715', '#2C1C18', '#33211B', '#38251D', '#38251D', '#33211B', '#2C1C18', '#241715', '#34303E']
    for y in range(y0, y1 + 1):                          # the staves and hoops
        for x in range(x0, x1 + 1):
            px[(x, y)] = '#110C12' if (y - y0) % 5 == 1 else shade[x - x0] if x % 3 else mix(shade[x - x0], '#0A0608', 0.4)
    for x in range(x0, x1 + 2):                          # the deck
        px[(x, y1 + 1)] = '#10131F'
        px[(x, y1 + 2)] = '#0A0C16'
    for i in range(12):                                  # a brace across them
        for x in (1 + i * 7 / 11, 8 - i * 7 / 11):
            px[(int(round(x)), 33 + i)] = '#070A14'
    for y in range(y1 + 3, ROOF_Y + 2):                  # the legs
        for x in (1, 8):
            px[(x, y)] = '#05070F'
    for p, c in px.items():
        v.base.put(*p, C(c))
    return set(px)


# ---- the next building and its searchlight

WINDOW = (58, 40, 62, 45)         # the lit window, and when it is lit
LIT = opened([not 9 <= k <= 17 for k in range(FRAMES)])


def next_building(v):
    """The next building's wall, its cornice and the searchlight's stand. Returns the pixels."""
    px = rect(WALL_X, WALL_Y, N - 1, N - 1)
    for (x, y) in px:
        c = '#0D101C' if x > WALL_X else '#1B2238'
        if y == WALL_Y:
            c = '#3A4568'
        elif y == WALL_Y + 1:
            c = '#080A12'
        elif y > WALL_Y + 2 and (y - WALL_Y) % 4 == 0 and x > WALL_X:
            c = '#121626'
        v.base.put(x, y, C(c))
    for p in rect(58, 51, 62, 56):
        v.base.put(*p, C('#070911'))
    for x in (58, 59, 60, 61):
        v.base.put(x, 34, C('#252D48'))
    for (x, y) in ((57, 33), (57, 32), (62, 33), (62, 32)):
        v.base.put(x, y, C('#1A2138'))
        px.add((x, y))
    px |= rect(58, 34, 61, 34)
    return px


def mast(v):
    """A radio mast on the next building's roof, a red lamp at its tip."""
    x, tip = 60, 9
    for y in range(tip - 3, tip + 4):
        for xx in range(x - 3, x + 4):
            d = math.hypot(xx - x, y - tip)
            if 0 < d < 3.2:
                v.back.put(xx, y, C(mix(fk.stops_colour(SKY, y), '#C4142E', 0.45 * (1 - d / 3.2))))
    for y in range(tip + 1, 27):
        v.base.put(x, y, C('#07070D'))
    for y, half in ((14, 1), (19, 2)):
        for xx in range(x - half, x + half + 1):
            v.base.put(xx, y, C('#07070D'))
    v.base.put(x, tip, C('#FF4A52'))


def lamp_frame(k):
    """The searchlight's drum and lens in frame k: the lens a sliver at the left while the
    beam points left, a full disc as it looks at us, gone while it points away."""
    cx, cy, r = 59.5, 30.0, 3.4
    f = {}
    for y in range(26, 34):
        for x in range(56, 64):
            d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if d <= r + 0.3:
                f[(x, y)] = '#3C4868' if y <= 27 else '#262E48' if y <= 29 else '#171C30'
    a = math.radians(TURN[k])
    face, off = math.sin(a), -math.cos(a) * r * 0.9
    hw = max(0.55 if abs(off) > 2.6 and math.cos(a) > 0 else 0.0, face * r * 0.85)
    if face > -0.75 and math.cos(a) > -0.6 and hw > 0:
        for y in range(27, 33):
            for x in range(55, 64):
                if ((x + 0.5 - cx - off) / (hw + 0.5)) ** 2 + ((y + 0.5 - cy) / 2.9) ** 2 <= 1:
                    f[(x, y)] = '#FFFFFF' if abs(y + 0.5 - cy) < 2 or face > 0.7 else '#C9D8FF'
    if face > 0.8:                                       # looking at us: a flare
        for d in range(1, 8):
            c = mix('#FFFFFF', '#33477E', d / 8)
            for q in ((cx - 0.5 - d, 30), (cx - 0.5 + d, 30), (cx - 0.5, 30 - d), (cx - 0.5, 30 + d)):
                q = (int(q[0]), int(q[1]))
                f[q] = c
    return f


# ---- the two men

# A man in profile, facing right; the other is this mirrored. h hat, b its band, c turned-up
# collar, f face in the hat's shadow, k cheek and chin, s coat, d its darker folds and sleeve,
# l its lapel and front edge, B belt, p trousers and shoes.
MAN = ["...hhhh....",
       "..hhhhhh...",
       "..bbbbbb...",
       ".hhhhhhhhh.",
       "...cfff....",
       "..ccfkff...",
       "..cccfkk...",
       "..ccccl....",
       "..sssssl...",
       ".sssssssl..",
       ".ssssssdl..",
       "sssssssdl..",
       "sssssssdl..",
       "sssssssdl..",
       ".sBBBBBBB..",
       ".ssssssdl..",
       ".ssssssdl..",
       ".ssssssdl..",
       ".ssssssdsl.",
       "sssssssdsl.",
       "sssssssdsl.",
       "sssssssdss.",
       "..pp..pp...",
       "..pp..pp...",
       "..ppp.ppp.."]
TONES = {
    'A': {'h': '#0B0B12', 'b': '#2A2C3E', 'c': '#222434', 'f': '#343D57', 's': '#141622', 'd': '#0B0C14',
          'l': '#262A3E', 'B': '#07070C', 'p': '#08080E', 'H': '#4B5168', 'e': '#8893BA', 'a': '#262A3E', 'm': '#141622',
          'u': '#0B0C14', 'v': '#222434', 'o': '#07080E', 'P': '#2A3048'},
    'B': {'h': '#100C0E', 'b': '#32282C', 'c': '#2C2428', 'f': '#343D57', 's': '#1C1719', 'd': '#100C0E',
          'l': '#322A2C', 'B': '#0A0708', 'p': '#0B090B', 'H': '#4B5168', 'e': '#8893BA', 'a': '#322A2C', 'm': '#1C1719',
          'u': '#100C0E', 'v': '#2C2428', 'o': '#0A0708', 'P': '#3C3234'},
}
# the cheek and chin below the shadow of the hat, dim, and with the beam on them
CHEEK = {'A': ('#96827C', '#BAA39A'), 'B': ('#8C8470', '#AAA088')}
FACE_Y, BELT_Y = (HAT_Y + 4, HAT_Y + 7), HAT_Y + 14
UPPER = FORE = 6           # an arm: shoulder to elbow, elbow to hand, the same in every pose
CASE = ["..kkkk..",
        "..k..k..",
        "tttttttt",
        "wywwwwyw",
        "wwwwwwww",
        "wwwwwwww",
        "qqqqqqqq"]
CASE_TONES = {'k': '#3A2014', 't': '#C08048', 'w': '#7E4A28', 'y': '#F0C868', 'q': '#4A2816'}
CASE_LIT = {'k': '#5A3420', 't': '#FFDCA4', 'w': '#A4663A', 'y': '#FFF0B8', 'q': '#5E361E'}

# The briefcase's handle, frame by frame: hanging at the left man's side as it comes out from behind
# his coat, out to the middle, held by both, and down at the right man's side. None: out of sight.
CASE_AT = [None, None, None, (26, 50), (27, 50), (28, 49), (29, 48), (30, 47), (31, 47), (31, 47),
           (31, 47), (31, 47), (32, 48), (34, 49), (35, 50), (36, 50), None, None, None, None]
# Each man's reaching hand, frame by frame: closed round the handle in every frame he has the case,
# which hangs below it (None: his arm is behind his coat).
HAND_A = [None, None, None, (27, 50), (28, 50), (29, 49), (30, 48), (31, 47), (31, 47), (31, 47),
          (31, 47), (31, 47), (27, 50), None, None, None, None, None, None, None]
HAND_B = [None, None, None, None, None, None, None, None, (36, 50), (32, 47),
          (32, 47), (32, 47), (32, 48), (34, 49), (35, 50), (36, 50), None, None, None, None]

CASE_AT, HAND_A, HAND_B = opened(CASE_AT), opened(HAND_A), opened(HAND_B)


def line(a, b):
    (x0, y0), (x1, y1) = a, b
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return [(int(round(x0 + (x1 - x0) * t / n)), int(round(y0 + (y1 - y0) * t / n))) for t in range(n + 1)]


def elbow(shoulder, hand):
    """Where the elbow is, below the line from shoulder to hand, with both halves of the arm at
    their own length."""
    (x0, y0), (x1, y1) = shoulder, hand
    d = min(math.hypot(x1 - x0, y1 - y0), UPPER + FORE - 0.01) or 0.01
    along = (UPPER ** 2 - FORE ** 2 + d * d) / (2 * d)
    out = math.sqrt(max(0.0, UPPER ** 2 - along ** 2))
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    side = 1 if ux > 0 else -1
    return x0 + ux * along - uy * out * side, y0 + uy * along + ux * out * side


def reaching(shoulder, hand):
    """An arm held out and down, never further than it is long: {(x, y): letter}, the sleeve three
    deep in the coat's own dark cloth, only its top a step lighter, and a gloved fist of two by two,
    one edge of it lighter, round what it holds."""
    if math.dist(shoulder, hand) > UPPER + FORE:
        raise ValueError(f'the hand at {hand} is out of reach')
    e = tuple(int(round(c)) for c in elbow(shoulder, hand))
    way = 1 if hand[0] > shoulder[0] else -1
    arm = {(x, y + dy) for (x, y) in line(shoulder, e) + line(e, (hand[0] - 2 * way, hand[1])) for dy in (-1, 0, 1)}
    f = {(x, y): 'a' if (x, y - 1) not in arm else 'u' if (x, y + 1) not in arm else 'm' for (x, y) in arm}
    for x in (hand[0], hand[0] - way):
        for y in (hand[1] - 1, hand[1]):
            f[(x, y)] = 'H'
    f[(hand[0], hand[1] - 1)] = 'e'
    return f


# The near arm, down the back of the coat, away from the other man: elbow a little out behind,
# the hand in the side pocket. From (A_X, 41); v its sleeve, o the seam in front of it, P the
# pocket's slit.
POCKETED = ["..vv..",
            ".vvvo.",
            ".vvvo.",
            "vvvo..",
            "vvvo..",
            "vvvo..",
            ".vvo..",
            ".vvvo.",
            ".ovvo.",
            "..PPP."]


def men(k):
    """The men and the briefcase in frame k: {(x, y): (whose, letter)}, whose 'A', 'B' or 'case'."""
    w = len(MAN[0])
    px = {}
    if CASE_AT[k]:
        hx, hy = CASE_AT[k]
        for j, row in enumerate(CASE):
            for i, ch in enumerate(row):
                if ch != '.':
                    px[(hx - 3 + i, hy + j)] = ('case', ch)
    for who, x0, flip in (('A', A_X, False), ('B', B_X, True)):
        for j, row in enumerate(MAN):
            for i, ch in enumerate(row):
                if ch != '.':
                    px[(x0 + (w - 1 - i if flip else i), HAT_Y + j)] = (who, ch)
        for j, row in enumerate(POCKETED):
            for i, ch in enumerate(row):
                if ch != '.':
                    px[(x0 + (w - 1 - i if flip else i), 41 + j)] = (who, ch)
    for who, hand, shoulder in (('A', HAND_A[k], (A_X + 7, 41)), ('B', HAND_B[k], (B_X + w - 8, 41))):
        if hand:
            px.update({p: (who, ch) for p, ch in reaching(shoulder, hand).items()})
    return px


# ---- the light on things

def edges(px):
    """The pixels of a shape that face the lamp: bare to the right, or above and up to the right."""
    return {(x, y) for (x, y) in px if (x + 1, y) not in px
            or not any((x + i, y - 1) in px for i in range(4))}


def shadowed(p, solid):
    """Does anything solid stand between p and the lamp?"""
    x, y = p[0] + 0.5, p[1] + 0.5
    dx, dy = LENS[0] - x, LENS[1] - y
    n = int(max(abs(dx), abs(dy)) * 1.5)
    return any((int(x + dx * t / n), int(y + dy * t / n)) in solid for t in range(2, n))


PUDDLES = [(31.5, 60.2, 11.5, 2.6), (6, 57.2, 7, 1.7)]     # centre x, y, half width, half height


def puddles():
    """The standing water on the roof: its pixels."""
    return {(x, y) for (x, y) in rect(0, ROOF_Y, WALL_X - 1, N - 1) for (cx, cy, hw, hh) in PUDDLES
            if ((x + 0.5 - cx) / hw) ** 2 + ((y + 0.5 - cy) / hh) ** 2 <= 1}


def mirrored(p, beam):
    """What a puddle shows at p: the sky, and the beam in it."""
    x, y = p
    a = max(beam.get((x, 47 - 2 * (y - 57)), 0.0), beam.get(p, 0.0))
    return mix(POOL, BEAM, min(0.85, 1.1 * a))


# The picture's palette, red,green,blue. Every colour goes to the nearest of these instead of to a
# palette fitted anew at each build, so that a change to one figure leaves the light, the sky and
# the town exactly as they are.
PALETTE = [tuple(float(v) for v in c.split(',')) for c in """
5,6,12.5 5.38,7,14.62 6.15,9.14,19.56 6.19,8.19,17.41 7.02,9.66,22 7.24,7.56,13.52 7.53,11,25.52 8,10,18
8,12,27.5 8,13,30 9,14,32 9.77,11.82,22.09 10,7,8 10,14,34 10,16,38 10.6,15.6,36 11,9,11 11,11.36,18.94 11,17,40
12,16,30 12,18,42 12,19,44 12,20,46 13,16,28 13,20,48 14,19,35 14,21,50 14,22,52 15.67,11,26.33 16,10,21
16,12,14 16,19,31 16,25,57 17,12,18 17,22,40 18,27,62 18.04,22.04,38.01 19,30,66 19.34,25.33,45.31
20.01,22.02,34.01 21,13,15 21,28,51 21,32,71 22.85,28.03,47.86 23,31,56 23.77,35.77,76 25.01,38,81 26,34,61
26,36,68 26.92,33.9,55.95 27,40,86 28,23,25 28.01,37,66 28.01,43,89.99 28.21,32.65,47.35 30,45,95
31.01,40.01,70.99 32,48,100 32.67,10.33,24.67 33,12,28 33.01,43.01,76 33.14,39.22,58.63 33.71,36.15,52.13
34.01,48.01,93.98 35,22,19 35,31,40 35.01,52.01,105.99 36,23,21 36.01,46.01,80.99 36.25,42.38,63.73
37.74,45.72,71.9 38.67,11.67,25.33 39,13,29 39.01,50,86 39.02,56.01,110.98 40.99,53,91.05 41.84,44.22,62.17
41.98,48.09,71.97 42,29,32 42,30,48 42,61,117 42.12,51.09,79.9 43.97,56.02,96.01 44,28,24 44,36,40
46.03,65.01,121.98 46.05,55.47,85.24 46.06,63.02,113.97 46.96,60.93,103.93 49.01,69,128 49.09,60.43,96.75
50,41.44,44 50.31,57.56,78.29 51.84,64.72,105.09 52,73,134 53.6,67.99,112.54 54,12.5,28 54.57,70.55,119.97
56,37,29 56,77,139 56.2,64.05,87.36 57.65,68.88,104.4 58,32,20 58.06,72.09,114.67 58.6,51,73.4 59,82,145
59.77,76.8,128.57 60,42,60 60,50,52 60.21,72.05,103.97 60.54,75.78,122.48 61.97,69.97,92.89 62,75,116.64
63,86,150 64.11,80.47,129.94 65,12.75,29.25 66,90,156 66.54,84.26,136.43 67.04,77.3,108.3 68.06,76.05,98.7
69.9,82.98,122.42 71.33,88.71,139.18 71.79,91.38,147.79 73.6,83.38,112.36 73.64,87.85,130.41 74,40,22 74,61,84
74.56,81.02,104.2 75.5,92.77,142.51 78.88,87.92,114.19 78.9,90.91,126.94 79.98,97.82,148.91 82.27,95.36,134.12
82.78,97.66,141.84 84.55,93.25,118.19 87.54,104.5,153.44 88.8,102.34,141.89 89,98.18,125.78 90.33,83.33,111
91.87,110.05,161.01 93.79,53.9,30.1 94.23,107.54,146.68 94.24,103.57,130.64 95.85,114.36,165.7
97.66,112.04,154.27 99.86,108.94,136.17 100,82,78 100.42,113.07,149.32 101.31,120.02,171.35 104.34,117.49,155.24
104.99,120.05,163.5 105.79,114.66,139.8 106,72,58 107.87,126.59,177.34 107.97,124.01,171.97 110.44,122.79,158.06
110.69,120.63,149.28 111,111,145 114.64,126.98,162.19 115.78,122.98,142.32 115.99,129.95,170.28
116.6,134.85,187.65 119.53,131.15,164.05 120.14,128.41,151.28 122.29,141.1,192.31 123.94,135.63,168.84 126,74,40
127.53,146.09,196.4 127.78,139.8,173.88 127.8,135.13,155.25 128.4,149.9,202.9 133.89,153.49,205.04
134.82,142.13,161.19 136.56,147.43,177.99 138,90,44 138,90,52 138.92,159.15,210.92 141.6,148.67,167.36
142,104,78 144,108,86 144.21,164.38,216.21 144.52,154.57,182.75 144.56,157.03,191.44 145,113.33,96.33
147.09,168.04,221.8 148.37,155.19,172.93 150.5,123.25,111.75 151.21,171.21,223.07 153.16,164.92,197.24
153.17,162.63,188.54 156.28,162.52,179 159.89,132.16,120.38 160,116,92 160.15,169.03,193.32 163.96,169.72,184.64
164,102,58 165.59,175.27,202 166.14,174.24,196.3 169,151,146 171.98,177.43,191.38 172.69,180.53,201.35
173.25,155.25,151.25 177.83,185.77,206.77 178,162,159 179.04,184.04,196.62 184.03,190.71,207.76
185.23,193.66,215.34 185.71,190.19,201.33 190.5,195.61,208.54 192,128,72 194.39,199.98,214.03 198,186,184
198.98,204.36,217.79 201,216,255 203.94,209.23,221.87 208,138,64 208,154,120 209.14,214.28,226.63
213.64,218.64,230.03 218.18,223.19,234.25 222,174,129 222,179,141 222,185,153 222.72,227.53,238.06 224,192,165
225.5,170,116.5 227.52,231.59,240.52 228.5,225,225 229.68,234.27,243.56 229.75,168,106.75 231,207,187 240,180,92
240,200,104 242,164,80 242,246,255 244,233,224 255,74,82 255,220,164 255,240,184 255,255,255
150,130,124 186,163,154 140,132,112 170,160,136
""".split()]


def fitted(f, seen={}):
    """A frame {(x, y): colour} in the palette's colours."""
    for c in f.values():
        if c not in seen:
            seen[c] = fk.hexc(min(PALETTE, key=lambda q: sum((a - b) ** 2 for a, b in zip(fk.rgb(c), q))))
    return {p: seen[c] for p, c in f.items()}


# ---- the picture

def paint(v):
    n = v.n
    fk.backdrop(v, SKY)
    city(v)
    coping, brick = parapet(v)
    roof_px = roof(v)
    tower = water_tower(v)
    mast(v)
    wall = next_building(v)
    near = coping | brick | roof_px | tower | wall
    figs = [men(k) for k in range(n)]
    beams = []
    for k in range(n):
        at = pointing(k, v.art)
        b = wedge(*at) if at else {}
        beams.append({p: a for p, a in b.items() if a >= 0.03 and (v.art or not fk.near_calm(*p))})
    water = puddles()

    def under(p):
        q = v.base.get(*p) or v.back.get(*p)
        return q[1]

    light = []
    for k in range(n):
        f = {}
        solid = set(figs[k])
        # the beam in the air, over the sky and the city
        for p, a in beams[k].items():
            if p not in near:
                f[p] = mix(under(p), mix(BEAM, BEAM_CORE, max(0.0, min(1.0, (a - 0.25) / 0.5))), min(0.95, a))
        # on the roof and the parapet, with the men's shadows in it
        for p in roof_px | coping | brick:
            a = beams[k].get(p, 0.0)
            if p in water:
                f[p] = mirrored(p, beams[k])
            elif a > 0 and not shadowed(p, solid):
                f[p] = mix(under(p), BEAM, a * (0.95 if p in coping else 0.6))
        # the water tower's edges
        for p in {q for q in edges(tower) if q[1] <= 30}:
            a = beams[k].get(p, 0.0)
            if a > 0.08 and (v.art or not fk.near_calm(*p)):
                f[p] = mix(under(p), EDGE_HALF, min(1.0, 0.35 + a))
        f.update({p: c for p, c in lamp_frame(k).items() if v.art or not fk.near_calm(*p)})
        # the window that goes out
        on = LIT[k]
        x0, y0, x1, y1 = WINDOW
        for (x, y) in rect(x0, y0, x1, y1):
            bar = x == 60 or y == 43
            f[(x, y)] = ('#8A5A2C' if bar else '#F0B45C' if y < 43 else '#D08A40') if on else '#161C30' if bar else '#090C16'
        light.append(f)
    for plane in (v.back, v.base):
        shades = fitted({p: c[1] for p, c in plane.px.items()})
        plane.px = {p: C(c) for p, c in shades.items()}
    v.anim('light', [fitted(f) for f in light], role='light', lit=False)

    frames = []
    for k in range(n):
        f = {}
        for who in ('A', 'B', 'case'):
            # the beam passes behind them: a soft rim on hat, shoulder and coat down to the belt,
            # face and collar in shadow
            mine = {p for p, (o, _) in figs[k].items() if o == who}
            rim = edges(mine)
            for p in mine:
                ch = figs[k][p][1]
                a = beams[k].get(p, 0.0)
                if who == 'case':
                    c = CASE_LIT[ch] if a > 0.2 else CASE_TONES[ch]
                else:
                    c = TONES[who].get(ch)
                    if ch in 'amuHe':                    # the sleeve and glove take no light
                        pass
                    elif ch == 'k':                      # a step brighter while the beam passes
                        c = CHEEK[who][any(beams[k].get((p[0] + dx, p[1] + dy), 0.0) > 0.15
                                           for dx in range(-4, 5) for dy in (-3, 0, 3))]
                    elif p in rim and ch not in 'pH' and (p[0] + 1, p[1]) not in mine:
                        if (FACE_Y[0] <= p[1] <= FACE_Y[1] or p[1] > BELT_Y):
                            a = 0.0
                        c = EDGE_SOFT if a > 0.1 else EDGE_DIM
                    elif p in rim and ch == 'h' and (p[0], p[1] - 1) not in mine and a > 0.1:
                        c = EDGE_SOFT
                f[p] = c
        frames.append(f)
    v.anim('men', [fitted(f) for f in frames], lit=False)


if __name__ == '__main__':
    fk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED)
