"""salsa-street: Salsa Night, the fourth of Music III: Summer Festival. A street party on a hot night in a
narrow street of our own: pastel stucco houses in hot pink, mango, turquoise and coral, with shutters and iron
balconies, look down on it from both sides, and people lean on the balconies to watch. Strings of warm bulbs hang
across the street from wall to wall in sagging arcs that zigzag down it and meet only at the walls. On a low
corner stage under a striped awning a small band plays: an upright bass, two trumpets, a timbales player with
his cowbell and a conga player. In the street before it the dancers: one couple large and clear in the middle,
and two more couples behind on the right. On a balcony across the street an old man in a straw hat sits with
his small dog.

The story, once a loop: frame 0 shows the front couple at the height of a spin, her skirt open like a flower
under his raised hand. She turns under his arm once more, the skirt flaring and folding, and on the last beat
of the phrase they stop face to face, arms out, as the trumpets lift their bells and hit; the bells catch the
light. Then the quiet: the couple dance the basic step hand in hand while the band plays on, the couples behind
spinning on their own beat. The man raises his arm again and she steps under it into the turn the loop began
with. The old man taps his slipper to the clave all the while, and when the trumpets hit, his dog turns round
once on the balcony.

How it keeps calm: everything moves on the shared beat of three frames (two that may change and one that
holds), so nothing goes there, back and there again inside half a second, and the bulbs hold steady.

The face keeps the still teal night sky behind the clock, open to the top corners: the houses stay low under it,
their roofs sloping away down the street, and the strings hang just below the date, rising only at the walls. The art version lets the houses rise, hangs
the strings in a zigzag across the whole sky and puts the moon between the rooftops."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, mix, stops_colour  # noqa: E402

SLUG = 'salsa-street'
FRAMES = 48
SPEED = 200
STEPS = 32                          # the beat's distinct moments in a loop
META = {"title": "Salsa Night", "category": "creative",
        "description": "A salsa street party on a hot night: a small band on a corner stage, couples spinning under "
                       "strings of warm bulbs, and an old man's dog on a balcony. #music #salsa #pixelart"}

SKY = [(0, '#051A26'), (8, '#07222D'), (16, '#0A2B35'), (24, '#0E333C'), (32, '#143C43'), (40, '#1A4448')]
ART_SKY = [(0, '#041722'), (10, '#08232E'), (20, '#0C2D37'), (30, '#123840'), (40, '#1A4448')]


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


def seg(x0, y0, x1, y1, w):
    vx, vy = x1 - x0, y1 - y0
    u = np.clip(((CX - x0) * vx + (CY - y0) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
    return np.hypot(CX - x0 - u * vx, CY - y0 - u * vy) <= w / 2


def poly(points):
    inside = np.zeros((N, N), bool)
    for (xa, ya), (xb, yb) in zip(points, points[1:] + points[:1]):
        cross = ((ya > CY) != (yb > CY))
        xs = xa + (CY - ya) * (xb - xa) / np.where(yb == ya, 1e-6, yb - ya)
        inside ^= cross & (CX < xs)
    return inside


def over(im, mask, c, a=1.0):
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + c * m


def put(im, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = c if not isinstance(c, str) else col(c)


def sprite(im, rows, legend, x0, y0, flip=False):
    """Paint a character grid with its top left at (x0, y0); flip mirrors it left to right."""
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and legend[ch] is not None:
                x = x0 + (w - 1 - i if flip else i)
                put(im, x, y0 + j, legend[ch])


# ---- the street in perspective: the eye at row VY, looking down the street from a balcony

VX, VY = 32, 38
GROUND = 26.0                       # the street's depth below the eye, in rows at the panel's edge


def side_s(x):
    """How near a wall's column is: 1 at the panel's edge, 0 at the vanishing point."""
    return abs(x + .5 - VX) / VX


def wall_row(x, w):
    """The row of a height w on a wall (w in rows at the panel's edge, below the eye positive)."""
    return VY + w * side_s(x)


def wall_w(x, y):
    return (y + .5 - VY) / max(1e-6, side_s(x))


# Each house: (side, near column, far column, height above the eye in edge rows (face, art), body colour, trim)
HOUSES = [
    ('L', 0, 11, (35, 70), '#EC5C98', '#3CC4BC'),       # hot pink, turquoise shutters
    ('L', 11, 17, (17.5, 40), '#F7A93E', '#2E8FB0'),    # mango, blue shutters
    ('L', 17, 22, (14, 30), '#46BFB0', '#F06A78'),      # turquoise, coral shutters
    ('R', 53, 64, (35, 70), '#F58A5E', '#3CC4BC'),      # coral, turquoise shutters
    ('R', 47, 53, (17.5, 44), '#B48CDC', '#F7C64C'),    # lilac, mango shutters
    ('R', 42, 47, (14, 32), '#F3D25C', '#E8508C'),      # mango-yellow, pink shutters
]
FAR = (22, 42, (12.5, 24), '#7A4E78', '#2E6A78')        # the house across the street's far end
STOREY = 15.0


def house_at(x, art):
    for side, x0, x1, hts, body, trim in HOUSES:
        if x0 <= x < x1:
            return side, x0, x1, hts[1] if art else hts[0], body, trim
    return None


def facade(art):
    """(colour image, kind mask) of the walls, the far house and the street, before light.
    kind: 0 sky, 1 wall, 2 window (dark), 3 window (lit), 4 shutter, 5 iron, 6 street, 7 roof edge, 8 door."""
    im = np.zeros((N, N, 3))
    kind = np.zeros((N, N), int)
    rng = np.random.RandomState(5)
    lit_pick = {}
    for y in range(N):
        for x in range(N):
            h = house_at(x, art)
            fx0, fx1, fh, fbody, ftrim = FAR
            if h:
                side, x0, x1, H, body, trim = h
                w = wall_w(x, y)
                if w < -H or w > GROUND:
                    continue
                # depth along the street: 1/s is proportional to it
                z0, z1, z = 1 / max(1e-3, side_s(x0 if side == 'L' else x1 - 1)), 1 / max(1e-3, side_s(x1 - 1 if side == 'L' else x0)), 1 / side_s(x)
                u = (z - z0) / max(1e-6, z1 - z0)
                c, kd = body, 1
                if w < -H + .9 * side_s(x) * 2:
                    c, kd = mix(body, '#FFF0E0', .35), 7          # a pale cornice along the roof
                else:
                    floor = GROUND - math.ceil((GROUND - w) / STOREY) * STOREY + STOREY   # this storey's floor line
                    hw = floor - w                                  # height above the floor
                    nw = 1
                    uu = (u * nw) % 1
                    top = 12.0
                    storey = int((GROUND - w) // STOREY)
                    railed = x1 - x0 > 8 or storey % 2 == 1
                    if floor <= GROUND - 1 and 0 < hw <= 1.6:       # a balcony's slab
                        c, kd = mix(body, '#20141C', .55), 5
                    elif railed and floor <= GROUND - 1 and hw <= 5.2 and .12 < uu < .88:   # its iron rail
                        bar = int(round(x * 1.0)) % 2 == 0
                        c, kd = ('#1C1620', 5) if (hw > 4.2 or bar) else (None, 1)
                        if c is None:
                            c, kd = body, 1
                    elif 2 < hw <= top and .3 < uu < .7:            # a tall window
                        key = (side, x0, int(u * nw), int((GROUND - w) // STOREY))
                        if key not in lit_pick:
                            lit_pick[key] = rng.rand() < (.55 if x1 - x0 > 8 else .35)
                        kd = 3 if lit_pick[key] else 2
                        c = '#FFC45C' if kd == 3 else '#14202A'
                    elif 2 < hw <= top and (.16 < uu <= .3 or .7 <= uu < .84):   # its open shutters
                        c, kd = trim, 4
                im[y, x] = col(c)
                kind[y, x] = kd
            elif fx0 <= x < fx1:
                s = side_s(fx0)
                top, bot = VY - (fh[1] if art else fh[0]) * s, VY + GROUND * s
                if top <= y + .5 <= bot:
                    w = (y + .5 - VY) / s
                    c, kd = fbody, 1
                    if y + .5 < top + 1:
                        c, kd = mix(fbody, '#FFF0E0', .3), 7
                    else:
                        floor = GROUND - math.ceil((GROUND - w) / STOREY) * STOREY + STOREY
                        hw = floor - w
                        u = (x - fx0) / (fx1 - fx0)
                        uu = (u * 4) % 1
                        if 2 < hw <= 12 and .3 < uu < .7:
                            kd = 3 if (int(u * 4) + int((GROUND - w) // STOREY)) % 3 == 0 else 2
                            c = '#FFC45C' if kd == 3 else '#14202A'
                        elif 2 < hw <= 12 and (.16 < uu <= .3 or .7 <= uu < .84):
                            c, kd = ftrim, 4
                    im[y, x] = col(c)
                    kind[y, x] = kd
    # the street: below every wall's foot, cobbles in the bulbs' warm light
    for y in range(N):
        for x in range(N):
            if kind[y, x] == 0 and y > VY:
                foot = VY + GROUND * side_s(x)
                if y + .5 >= min(foot, VY + GROUND * side_s(FAR[0])):
                    kind[y, x] = 6
    return im, kind


def sky(art):
    stops = ART_SKY if art else SKY
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    stars = [(3, 2), (14, 3), (50, 5), (61, 11), (26, 1), (39, 2), (8, 9), (57, 2)]
    for x, y in stars:
        if art or not (10 <= x <= 54 and y <= 26):
            im[y, x] = im[y, x] * .5 + col('#CFE8E0') * .5
    return im


def street(im, kind):
    """Cobbles: courses that widen towards us, each cut at its own places, with faint joints."""
    rng = np.random.RandomState(9)
    base = col('#3A2236')
    for y in range(N):
        d = (y + .5 - VY) / GROUND                     # 0 far .. 1 at the panel's foot
        for x in range(N):
            if kind[y, x] != 6:
                continue
            c = base * (.8 + .25 * d)
            course = int((y - VY) ** 1.25)
            if (y - VY) > 3 and int((y - VY) ** 1.25 * .55) != int((y + 1 - VY) ** 1.25 * .55):
                c = c * .82
            elif (x + 7 * course) % max(3, int(7 * d + 2)) == 0:
                c = c * .88
            im[y, x] = c + rng.rand() * .015
    return im



# ---- the strings of bulbs: arcs from wall to wall, each meeting the next only at a wall

FACE_STRINGS = [((1.5, 21.5), (62.5, 21.5), 6.2), ((62.5, 25.0), (1.5, 28.5), 4.0)]
ART_STRINGS = [((1.5, 1.5), (62.5, 6.0), 6.5), ((62.5, 9.5), (1.5, 13.5), 7.5), ((1.5, 17.0), (62.5, 21.0), 7.0),
               ((62.5, 24.5), (1.5, 28.5), 5.0)]
GAP = 5


def arc_y(a, b, sag, x):
    (xa, ya), (xb, yb) = a, b
    u = (x - xa) / (xb - xa)
    return ya + (yb - ya) * u + 4 * sag * u * (1 - u)


def strings(art):
    """(wire pixels, bulb spots): the wire as a set of (x, y), each bulb's top left (x, y) of its 2x2."""
    wire, spots = set(), []
    for a, b, sag in (ART_STRINGS if art else FACE_STRINGS):
        lo, hi = sorted((a[0], b[0]))
        for x in range(int(math.ceil(lo)), int(hi) + 1):
            wire.add((x, int(math.floor(arc_y(a, b, sag, x + .5)))))
        for x in range(int(lo) + 3, int(hi) - 1, GAP):
            spots.append((x, int(math.floor(arc_y(a, b, sag, x + 1))) + 1))
    return wire, spots


def string_crossings(art):
    """Pairs of strings that cross, or come within 2 rows of each other more than 4 columns from a wall where
    they meet: there should be none. Strings meet only at the walls."""
    ss = ART_STRINGS if art else FACE_STRINGS
    out = []
    for i, (a, b, sag) in enumerate(ss):
        for c, d, sag2 in ss[i + 1:]:
            meet = {p for p in (a, b)} & {p for p in (c, d)}
            xs = [x for x in np.arange(3.0, 61.0, .5) if all(abs(x - m[0]) > 4 for m in meet)]
            diffs = [arc_y(a, b, sag, x) - arc_y(c, d, sag2, x) for x in xs]
            if min(diffs) * max(diffs) < 0 or min(abs(v) for v in diffs) < 2:
                out.append((a, c, round(min(diffs), 1), round(max(diffs), 1)))
    return out


def bulb_light(spots, radius=11.0):
    """How much warm light the bulbs throw on each pixel."""
    L = np.zeros((N, N))
    for x, y in spots:
        d = np.hypot(XX - x - .5, (YY - y - .5) * 1.1)
        L += np.clip(1 - d / radius, 0, 1) ** 1.6 * .55
    return np.clip(L, 0, 1.4)


WARM = col('#FFC070')
NIGHT = col('#0C2A34')


def lit(base, light, shade=.42):
    """A material in the night (teal shade) and in the bulbs' warm light."""
    night = base * shade + NIGHT * .4
    warm = base * (.6 + .45 * WARM) * 1.04
    a = np.clip(light, 0, 1)[..., None] if isinstance(light, np.ndarray) else min(1, light)
    return night * (1 - a) + warm * a



# ---- the front couple: limbs as thick lines between joints, heads drawn by hand

SKIN_HER = ('#B8784C', '#8A5236', '#D89A68')        # mid, shade, light
SKIN_HIM = ('#82503A', '#5A3424', '#A06A48')
DRESS = ('#E8307C', '#9C1A58', '#FF74A8', '#FFC2D4')  # mid, shade, light, petal rim
SHIRT = ('#2CB8B0', '#1A7A80', '#7CE8D8')
TROUSERS = ('#1E2238', '#121426', '#3A4060')
HAIR = ('#1E1218', '#4A2A22')
SHOE_HER, SHOE_HIM = '#F6C25A', '#2A1A14'

HEADS = {
    # woman: h hair, H lit hair, s skin, z skin shade, e eye, m mouth, f flower, F flower heart
    ('her', 'front'): ['..hhhh..', '.hHhhhhf', '.hsssshF', '.hesseh.', '.hsmmsh.', '..zssz..'],
    ('her', 'right'): ['.hhhh...', 'hhHhhh..', 'hhhsss..', 'hhhsesz.', '.hhssm..', '..zsz...'],
    ('her', 'back'): ['..hhhh..', '.hHhhhh.', '.hhhhhhf', '.hhhhhhF', '.zhhhhz.', '..zssz..'],
    # man: short dark hair with a lit edge
    ('him', 'front'): ['..hhhh..', '.hHHhhh.', '.hsssss.', '.sesses.', '.ssmmss.', '..zssz..'],
    ('him', 'right'): ['.hhhh...', '.hHHhh..', '.hhsss..', '.hhsesz.', '..sssm..', '..zsz...'],
}


def head(im, who, facing, cx, top, flip=False):
    skin = SKIN_HER if who == 'her' else SKIN_HIM
    key = {'h': HAIR[0], 'H': HAIR[1], 's': skin[0], 'z': skin[1], 'e': '#140A10',
           'm': '#7A2A2A' if who == 'her' else '#3A1812', 'f': '#FFB43C', 'F': '#FF6A3C'}
    rows = HEADS[(who, facing)]
    sprite(im, rows, key, cx - 4 if not flip else cx - 3, top, flip)


def limb(im, pts, w, c):
    m = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        m |= seg(x0, y0, x1, y1, w)
    return over(im, m, col(c)), m


def skirt(im, cx, wy, xl, xr, yl, yr, droop, n=6, twist=0.0, wl=1.6, wr=1.6, dress=DRESS,
          ruffle=('#FFB43C', '#FF7A4C'), small=False):
    """A skirt seen from a little above: a bell from the waist (cx, wy) out to a scalloped hem that runs from
    (xl, yl) to (xr, yr), sagging `droop` in the middle. Its folds fan out from the waist as petals, each lit
    in its middle and darker at its edges, with a gold ruffle along the hem. twist turns the petals (0..1)."""
    hem = []
    for i in range(61):
        t = i / 60
        bump = abs(math.sin(n * math.pi * t))
        hem.append((xl + (xr - xl) * t, yl + (yr - yl) * t + droop * math.sin(math.pi * t) + .9 * bump))
    m = poly([(cx - wl, wy)] + hem + [(cx + wr, wy)])
    # each petal's place by the angle from the waist
    ang = np.arctan2(CY - wy + 1.5, CX - cx)
    a0, a1 = math.atan2(yr - wy + 1.5, xr - cx), math.atan2(yl - wy + 1.5, xl - cx)
    u = (ang - a0) / (a1 - a0) * n + twist
    within = np.abs((u % 1) - .5) * 2                     # 0 at a petal's middle, 1 at its edge
    im = over(im, m, col(dress[0]))
    im = over(im, m & (within > .62), col(dress[1]), .85)
    im = over(im, m & (within < .28) & (CY < (yl + yr) / 2 + droop * .6), col(dress[2]), .8)
    # the ruffle: the hem's last row in each column
    ruffle_c = ruffle
    below = np.zeros_like(m)
    below[:-1] = m[1:]
    ruffle = m & ~below
    im = over(im, ruffle, col(ruffle_c[0]))
    if not small:
        under = np.zeros_like(m)
        under[:-2] = m[2:]
        im = over(im, m & ~under & ~ruffle, col(ruffle_c[1]), .8)
    return im, m


# Poses, in pixels of the front couple from the feet's middle (y up is negative). Woman: legs, skirt (waist x, waist
# y, hem left x, hem right x, hem left y, hem right y, droop, twist, petals), torso (shoulders' middle x, waist x,
# shoulder half width, waist half width), arms [(points, drawn in front?)], head (middle x, facing, flipped),
# hair (a swinging tail, or None).
HER = {
    'front': dict(legs=[[(-.3, -6.5), (.1, 1.5)], [(1.6, -6.5), (2.8, 1.2)]],
                  skirt=(.5, -12.4, -9.0, 10.0, -7.0, -7.6, 1.6, 0.0, 6), torso=(.5, .5, 2.7, 1.3),
                  arms=[([(-2.0, -16.8), (-3.0, -21.5), (-2.0, -28.0)], False),
                        ([(3.0, -16.8), (5.6, -15.5), (8.0, -17.0)], True)],
                  head=(.5, 'front', False), hair=[(3.0, -21.5), (5.0, -20.5), (6.4, -21.4)]),
    'side_r': dict(legs=[[(-.6, -6.5), (-2.2, 1.2)], [(.8, -6.5), (1.4, 1.5)]],
                   skirt=(.2, -12.4, -11.0, 7.0, -9.2, -6.6, 1.3, .3, 6), torso=(.2, .3, 1.9, 1.3),
                   arms=[([(-.8, -16.8), (-2.6, -22.0), (-2.0, -28.0)], False),
                         ([(1.2, -16.8), (3.4, -14.6), (5.2, -15.4)], True)],
                  head=(.6, 'right', False), hair=[(-2.2, -21.8), (-4.6, -20.6), (-6.2, -21.2)]),
    'back': dict(legs=[[(-.3, -6.5), (-.1, 1.5)], [(1.4, -6.5), (2.0, 1.4)]],
                 skirt=(.5, -12.4, -10.0, 10.0, -7.4, -7.2, 1.6, .5, 6), torso=(.5, .5, 2.7, 1.3),
                 arms=[([(-2.0, -16.8), (-3.0, -21.5), (-2.0, -28.0)], True),
                       ([(3.0, -16.8), (5.6, -18.0), (8.2, -17.4)], True)],
                 head=(.5, 'back', False), hair=[(-2.4, -21.4), (-4.4, -20.4), (-6.0, -21.0)]),
    'side_l': dict(legs=[[(.6, -6.5), (2.4, 1.2)], [(-.6, -6.5), (-.8, 1.5)]],
                   skirt=(.4, -12.4, -6.6, 11.0, -6.6, -9.2, 1.3, .7, 6), torso=(.2, .3, 1.9, 1.3),
                   arms=[([(.0, -16.8), (-1.6, -22.0), (-2.0, -28.0)], True),
                         ([(1.0, -16.8), (3.0, -14.0), (4.0, -12.8)], True)],
                   head=(.0, 'right', True), hair=[(3.0, -21.6), (5.2, -20.4), (6.8, -21.0)]),
    'fold': dict(legs=[[(-.3, -6.0), (-.6, 1.5)], [(1.4, -6.0), (2.0, 1.4)]],
                 skirt=(.5, -12.4, -6.2, 7.6, -5.2, -6.8, .9, .35, 5), torso=(.5, .5, 2.6, 1.3),
                 arms=[([(-2.0, -16.8), (-4.0, -20.0), (-4.6, -24.4)], False),
                       ([(3.0, -16.8), (5.2, -14.4), (7.2, -14.0)], True)],
                 head=(.5, 'front', False), hair=[(3.0, -21.2), (4.6, -19.8)]),
    'stop': dict(legs=[[(.8, -6.0), (1.8, 1.4)], [(-.6, -6.0), (-2.2, 1.4)]],
                 skirt=(.3, -12.4, -5.4, 6.2, -4.8, -5.6, .8, .15, 5), torso=(.2, .2, 1.9, 1.3),
                 arms=[([(-1.2, -16.8), (-2.4, -14.8), (-3.4, -14.6)], True),
                       ([(1.4, -16.8), (4.6, -19.4), (8.0, -22.6)], True)],
                 head=(-.2, 'right', True), hair=None),
    'basic_a': dict(legs=[[(.8, -6.0), (1.4, 1.4)], [(-.6, -6.0), (-2.4, 1.4)]],
                    skirt=(.3, -12.4, -6.0, 5.4, -5.4, -4.8, .8, .2, 5), torso=(.2, .2, 1.9, 1.3),
                    arms=[([(-1.2, -16.8), (-2.4, -14.8), (-3.4, -14.6)], True),
                          ([(1.4, -16.8), (2.6, -14.2), (2.2, -12.6)], True)],
                    head=(-.2, 'right', True), hair=None),
    'basic_b': dict(legs=[[(.8, -6.0), (2.6, 1.4)], [(-.6, -6.0), (-.8, 1.4)]],
                    skirt=(.3, -12.4, -5.0, 6.4, -4.8, -5.4, .8, .7, 5), torso=(.2, .2, 1.9, 1.3),
                    arms=[([(-1.2, -16.8), (-2.4, -14.8), (-3.4, -14.6)], True),
                          ([(1.4, -16.8), (2.6, -14.2), (2.2, -12.6)], True)],
                    head=(-.2, 'right', True), hair=None),
    'prep': dict(legs=[[(-.3, -6.0), (-.4, 1.5)], [(1.4, -6.0), (2.4, 1.4)]],
                 skirt=(.5, -12.4, -5.8, 6.8, -5.0, -5.6, .9, .5, 5), torso=(.5, .5, 2.6, 1.3),
                 arms=[([(-2.0, -16.8), (-3.6, -20.6), (-3.0, -25.0)], False),
                       ([(3.0, -16.8), (4.6, -14.6), (4.4, -12.8)], True)],
                 head=(.5, 'front', False), hair=None),
}
# Man: legs, torso (shoulders' x), arms, head (x, facing, flipped).
HIM = {
    'up': dict(legs=[[(-1.2, -11), (-1.8, -5.5), (-2.0, 0)], [(1.4, -11), (2.2, -5.5), (2.0, 0)]],
               arms=[([(-3.0, -20.6), (-4.8, -16.6), (-3.2, -13.6)], True),
                     ([(3.0, -20.6), (5.2, -25.0), (6.8, -30.4)], True)], head=(0, 'front', False)),
    'up_b': dict(legs=[[(-1.2, -11), (-2.6, -5.5), (-3.4, 0)], [(1.4, -11), (1.8, -5.5), (1.6, 0)]],
                 arms=[([(-3.0, -20.6), (-4.8, -16.6), (-3.2, -13.6)], True),
                       ([(3.0, -20.6), (5.2, -25.0), (6.8, -30.4)], True)], head=(0, 'front', False)),
    'lower': dict(legs=[[(-1.2, -11), (-1.8, -5.5), (-2.0, 0)], [(1.4, -11), (2.2, -5.5), (2.0, 0)]],
                  arms=[([(-3.0, -20.6), (-4.8, -16.6), (-3.2, -13.6)], True),
                        ([(3.0, -20.6), (5.6, -23.0), (6.6, -26.6)], True)], head=(0, 'front', False)),
    'stop': dict(legs=[[(-1.2, -11), (-2.8, -5.5), (-3.6, 0)], [(1.4, -11), (2.4, -5.5), (2.6, 0)]],
                 arms=[([(-3.0, -20.6), (-6.0, -23.4), (-8.4, -27.0)], True),
                       ([(2.6, -20.6), (4.4, -17.4), (5.6, -16.0)], True)], head=(.3, 'right', False)),
    'basic_a': dict(legs=[[(-1.2, -11), (-1.6, -5.5), (-2.0, 0)], [(1.4, -11), (3.0, -5.5), (3.8, 0)]],
                    arms=[([(-3.0, -20.6), (-4.0, -16.4), (-3.0, -13.8)], True),
                          ([(2.6, -20.6), (4.4, -17.4), (5.6, -16.0)], True)], head=(.3, 'right', False)),
    'basic_b': dict(legs=[[(-1.2, -11), (-2.8, -5.5), (-3.6, 0)], [(1.4, -11), (1.8, -5.5), (1.6, 0)]],
                    arms=[([(-3.0, -20.6), (-4.0, -16.4), (-3.0, -13.8)], True),
                          ([(2.6, -20.6), (4.4, -17.4), (5.6, -16.0)], True)], head=(.3, 'right', False)),
    'prep': dict(legs=[[(-1.2, -11), (-1.8, -5.5), (-2.0, 0)], [(1.4, -11), (2.2, -5.5), (2.0, 0)]],
                 arms=[([(-3.0, -20.6), (-4.8, -16.6), (-3.2, -13.6)], True),
                       ([(3.0, -20.6), (5.6, -22.6), (6.6, -25.6)], True)], head=(0, 'front', False)),
}

SMALL_HEADS = {
    ('her', 'front'): ['.hh.', 'hssh', '.sz.'], ('her', 'back'): ['.hh.', 'hhhh', '.zz.'],
    ('her', 'right'): ['hhh.', 'hhss', '.zs.'],
    ('him', 'front'): ['.hh.', 'hssh', '.ss.'], ('him', 'right'): ['hhh.', 'hss.', '.zs.'],
}


def P(x, y, sc, p):
    return (x + p[0] * sc, y + p[1] * sc)


def woman(im, x, y, pose, sc=1.0, dress=DRESS, skin=SKIN_HER, hair=HAIR, ruffle=('#FFB43C', '#FF7A4C')):
    d = HER[pose]
    lw = max(1.0, 1.9 * sc)
    for i, leg in enumerate(d['legs']):
        pts = [P(x, y, sc, q) for q in leg]
        im, _ = limb(im, pts, lw, skin[1] if i == 0 else skin[0])
        fx, fy = pts[-1]
        im = over(im, seg(fx - .7 * sc - .2, fy + .2, fx + .7 * sc + .2, fy + .2, max(1.0, 1.6 * sc)), col(SHOE_HER))
    for pts, front in d['arms']:
        if not front:
            im, _ = limb(im, [P(x, y, sc, q) for q in pts], max(1.0, 1.9 * sc), skin[0])
    wx, wy, xl, xr, yl, yr, droop, twist, n = d['skirt']
    im, _ = skirt(im, x + wx * sc, y + wy * sc, x + xl * sc, x + xr * sc, y + yl * sc, y + yr * sc, droop * sc,
                  n, twist, 1.6 * sc, 1.6 * sc, dress, ruffle, small=sc < .8)
    sx, wx2, sh, wh = d['torso']
    top = y - 17.5 * sc
    body = poly([(x + (sx - sh) * sc, top), (x + (sx + sh) * sc, top), (x + (wx2 + wh) * sc, y - 11.6 * sc),
                 (x + (wx2 - wh) * sc, y - 11.6 * sc)])
    im = over(im, body, col(dress[0]))
    if sc >= .8:
        im = over(im, body & (CX < x + (sx - .6) * sc), col(dress[1]), .6)
        im = over(im, body & (CY < top + 1), col(dress[2]), .7)
    if d['hair']:
        im, _ = limb(im, [P(x, y, sc, q) for q in d['hair']], max(1.0, 1.7 * sc), hair[0])
    hx_, facing, flip = d['head']
    if sc >= .8:
        im = over(im, seg(x + hx_ - .3, y - 19.0, x + hx_ + .5, y - 18.0, 1.6), col(skin[1]))
        head(im, 'her', facing, int(round(x + hx_ + .5)), int(round(y - 24.5)), flip)
    else:
        rows = SMALL_HEADS[('her', facing)]
        sprite(im, rows, {'h': hair[0], 's': skin[0], 'z': skin[1]}, int(round(x + hx_ * sc - 1.5)),
               int(round(y - 20.5 * sc)), flip)
    for pts, front in d['arms']:
        if front:
            im, _ = limb(im, [P(x, y, sc, q) for q in pts], max(1.0, 1.8 * sc), skin[0])
    return im


def man(im, x, y, pose, sc=1.0, shirt=SHIRT, skin=SKIN_HIM, trousers=TROUSERS, hair=HAIR):
    d = HIM[pose]
    lw = max(1.0, 2.4 * sc)
    for i, leg in enumerate(d['legs']):
        pts = [P(x, y, sc, q) for q in leg]
        im, _ = limb(im, pts, lw, trousers[0] if i == 0 else trousers[2])
        fx, fy = pts[-1]
        way = -1 if i == 0 else 1
        im = over(im, seg(fx, fy + .9 * sc, fx + way * 1.6 * sc, fy + .9 * sc, max(1.0, 1.6 * sc)), col(SHOE_HIM))
    top = y - 21.5 * sc
    body = poly([(x - 3.2 * sc, top), (x + 3.4 * sc, top), (x + 2.6 * sc, y - 11 * sc), (x - 2.6 * sc, y - 11 * sc)])
    im = over(im, body, col(shirt[0]))
    if sc >= .8:
        im = over(im, body & (CX < x - 1.0), col(shirt[1]), .7)
        im = over(im, body & (CY < top + 1), col(shirt[2]), .7)
        im = over(im, seg(x - 2.6, y - 11.4, x + 2.6, y - 11.4, 1.4), col(trousers[1]))
    for pts, front in d['arms']:
        pts = [P(x, y, sc, q) for q in pts]
        im, _ = limb(im, pts, max(1.0, 2.1 * sc), shirt[1] if pts[0][0] < x else shirt[0])
        hxp, hyp = pts[-1]
        im = over(im, disc(hxp + .1, hyp - .2, max(.7, 1.15 * sc)), col(skin[0]))
    hx_, facing, flip = d['head']
    if sc >= .8:
        im = over(im, seg(x, y - 22.6, x, y - 21.6, 1.8), col(skin[1]))
        head(im, 'him', facing, int(round(x + hx_ + .5)), int(round(y - 28.6)), flip)
    else:
        rows = SMALL_HEADS[('him', facing)]
        sprite(im, rows, {'h': hair[0], 's': skin[0], 'z': skin[1]}, int(round(x + hx_ * sc - 1.5)),
               int(round(y - 25 * sc)), flip)
    return im

# ---- the band on the corner stage: hand-drawn sprites, 14 rows a player, feet on the deck at row DECK

DECK = 50
BAND_SHIRT = ('#F2E4C6', '#BCA88E')
BAND_SKIN = {'bass': ('#5A3424', '#3E2218'), 't1': ('#C48A5C', '#94603E'), 't2': ('#7E4A30', '#5A321E'),
             'tim': ('#A86C44', '#7A4A2E'), 'conga': ('#4E2C1E', '#341C14')}
BAND_HAIR = {'bass': ('#B8B4B4', '#E6E2DC'), 't1': ('#2A1A16', '#5A3A2C'), 't2': ('#1A1014', '#4A3030'),
             'tim': ('#2A1814', '#6A4430'), 'conga': ('#1A1014', '#463038')}

TRUMPET = {   # in profile, facing right; y the tube, B the bell, a the arm and hands
    'play': ['.hhh.......', 'hHhhh......', 'hhsse......', '.hssyyyyBB.', '..zaa.y..B.',
             '.cccc......', '.cccc......', '.cccc......', '.CccC......', '.tttt......',
             '.tt.t......', '.tt.t......', '.tt.t......', '.kk.k......'],
    'lift': ['.hhh....BB.', 'hHhhh..yB..', 'hhsse.y....', '.hssyy.....', '..zaa......',
             '.cccc......', '.cccc......', '.cccc......', '.CccC......', '.tttt......',
             '.tt.t......', '.tt.t......', '.tt.t......', '.kk.k......'],
}
CONGA = {   # facing us behind two congas; W the drum heads, w the staves, r the hoop; hands strike in turn
    'a': ['..hhh...', '.hHhhh..', '.hsesh..', '..sss...', '.ccccc..', 'cccccccc', 'a.ccc..a',
          'WWW.WWa.', 'rrr.rrr.', 'www.www.', 'wqw.wqw.', 'www.www.', 'www.www.', '.w...w..'],
    'b': ['..hhh...', '.hHhhh..', '.hsesh..', '..sss...', '.ccccc..', 'cccccccc', 'a.ccc...',
          'aWW.WWW.', 'rrr.rrr.', 'www.www.', 'wqw.wqw.', 'www.www.', 'www.www.', '.w...w..'],
}
TIMBALES = {   # facing us behind two shallow drums and a cowbell; | the sticks
    'a': ['..hhh....', '.hHhhh...', '.hsesh...', '..sss.|..', '.ccccca..', '.acccc...', 'a.ccc....',
          'GGG.GGGb.', 'ggg.gggb.', '.d.....d.', '.dtttt.d.', '.dt..t.d.', '.dt..t.d.', '.dk..k.d.'],
    'b': ['..hhh....', '.hHhhh...', '|hsesh...', 'a.sss....', '.acccc...', '..cccca..', '..ccc..a.',
          'GGG.GGGb.', 'ggg.gggb.', '.d.....d.', '.dtttt.d.', '.dt..t.d.', '.dt..t.d.', '.dk..k.d.'],
}
BASS = {   # an upright bass, the player behind its left shoulder; n the neck, v the body, f the f-holes
    'a': ['.hhh...n.', 'hHhhh..n.', 'hhsse..n.', '.sss..an.', '.zs..a.n.', 'cccca.vnv', 'cccc.vvvv',
          'cccc.vfvf', 'cccc.vvvv', 'tta.vvvvvv', 'tt.vvfvfvv', 'tt.vvvvvvv', 'tt..vvvvv.', 'kk....e...'],
    'b': ['.hhh...n.', 'hHhhh..n.', 'hhsse..n.', '.sss...a.', '.zs..aan.', 'cccc..vnv', 'cccc.vvvv',
          'cccc.vfvf', 'ccca.vvvv', 'tt.avvvvvv', 'tt.vvfvfvv', 'tt.vvvvvvv', 'tt..vvvvv.', 'kk....e...'],
}


def band_key(who, glint=0.0, back=False):
    sk_, hr = BAND_SKIN[who], BAND_HAIR[who]
    brass = mix('#E8A838', '#FFF8D0', glint)
    shirt = [mix(c, '#6A4A50', .28) for c in BAND_SHIRT] if back else BAND_SHIRT
    return {'h': hr[0], 'H': hr[1], 's': sk_[0], 'z': sk_[1], 'a': sk_[0], 'e': '#120A0E',
            'c': shirt[0], 'C': shirt[1], 't': '#262238', 'k': '#140E12',
            'y': '#D0881C', 'B': brass, 'W': '#F2DEB8', 'w': '#A8522E', 'q': '#7A3820',
            'r': '#E0B860', 'G': '#E4E8F0', 'g': '#80889C', 'b': '#B0B4BC', 'd': '#6A7080', '|': '#F0D8A8',
            'n': '#2A1610', 'v': '#B0602C', 'f': '#2A140E'}


BAND_AT = {'bass': (-2, 0), 't2': (9, -2), 't1': (6, 0), 'tim': (15, 0), 'conga': (22, 0)}


def band(im, t, art):
    """The five players: each holds a playing pose three or more frames, the trumpets lift on the riff."""
    riff = 8 <= t <= 11 or 28 <= t <= 31
    b = (t // 2) % 2
    glint = 1.0 if 8 <= t <= 11 else (.45 if riff else 0.0)
    x, dy = BAND_AT['bass']
    sprite(im, BASS['ab'[(t // 2) % 2]], band_key('bass'), x, DECK - 14 + dy)
    x, dy = BAND_AT['t2']
    sprite(im, TRUMPET['lift' if riff else 'play'], band_key('t2', glint, True), x, DECK - 14 + dy)
    x, dy = BAND_AT['t1']
    sprite(im, TRUMPET['lift' if riff else 'play'], band_key('t1', glint), x, DECK - 14 + dy)
    x, dy = BAND_AT['tim']
    sprite(im, TIMBALES['ab'[b]], band_key('tim'), x, DECK - 14 + dy)
    x, dy = BAND_AT['conga']
    sprite(im, CONGA['ab'[1 - b]], band_key('conga'), x, DECK - 14 + dy)
    return im


def stage(im, art):
    """The low deck, the dark wall under the awning and the awning itself, striped, with a scalloped edge."""
    x1 = 30
    for y in range(31, DECK):
        for x in range(0, x1):
            lamp = max(0, 1 - math.hypot(x - 14, (y - 35) * 1.4) / 22)
            im[y, x] = col(mix(mix('#3A1E36', '#6A3442', (y - 31) / 19), '#C8705A', lamp * .55))
    im[DECK:DECK + 1, 0:x1] = col('#C08A58')                      # the deck's lit edge
    im[DECK + 1:DECK + 4, 0:x1] = col('#4A2A24')                  # its front
    im[DECK + 1, 0:x1] = col('#6A3E2C')
    for x in range(0, x1, 4):
        im[DECK + 1:DECK + 4, x] = col('#3A1E1C')
    for y in range(28, 33):                                        # the awning, sloping down towards us
        for x in range(0, x1 + 1):
            stripe = (x // 3) % 2
            c = '#3CC4BC' if stripe else '#F4E8D0'
            shade = .75 + .25 * (y - 28) / 4
            im[y, x] = col(c) * shade
    for x in range(0, x1 + 1):                                     # scallops
        if x % 3 != 2:
            im[33, x] = col('#3CC4BC' if (x // 3) % 2 else '#F4E8D0') * .8
    im[28, 0:x1 + 1] = col('#FFF6E4')
    for x in (0, x1 - 1):                                          # the posts
        im[34:DECK, x] = col('#6A5048')
    return im


def static(art):
    im = sky(art)
    fac, kind = facade(art)
    wire, spots = strings(art)
    L = bulb_light(spots)
    # the street's general glow: stronger low down and near the stage
    L = L + np.clip((YY - 24) / 40, 0, 1) * .55 + np.clip(1 - np.hypot(XX - 10, YY - 44) / 24, 0, 1) * .35
    near = (XX < 11) | (XX >= 53)
    L = np.where(near, L + .3 + .2 * np.clip((YY - 6) / 30, 0, 1), L * (.45 if art else .62))   # the middle in shade
    # under the balcony across the street the near house's ground floor is in shade, so the dancers there show
    L = np.where((XX >= 53) & (YY >= BALCONY_Y + 2), L * .35, L)
    L = np.where((XX >= 42) & (XX < 53) & (YY >= 34), L * .6, L)
    wall = np.isin(kind, (1, 4, 5, 7, 2))
    im[wall] = lit(fac, L)[wall]
    win = kind == 3
    im[win] = fac[win] * (.75 + .25 * np.clip(L, 0, 1))[win][..., None]
    shade = win & (((XX >= 53) & (YY >= BALCONY_Y + 2)) | ((XX >= 11) & (XX < 53) & (YY < (40 if art else 30))))
    im[shade] = im[shade] * .55 + NIGHT * .3
    im = street(im, kind)
    st = kind == 6
    im[st] = lit(im, L * .9, .9)[st]
    for x, y in wire:
        put(im, x, y, col('#5A4232'))
    for x, y in spots:
        for dx, dy, c in ((0, 0, '#FFF2C8'), (1, 0, '#FFE49A'), (0, 1, '#FFD27A'), (1, 1, '#E8A04C')):
            put(im, x + dx, y + dy, col(c))
    return im


# ---- people leaning on the near houses' balconies to watch (still: they sit in the clock's columns)

WATCHER = ['.hh.', 'hssh', '.ss.', 'cccc', 'acca']
WATCHERS = [  # x, top row, hair, skin, shirt
    (2, 12, '#2A1A16', '#C48A5C', '#F6C24A'),
    (6, 15, '#5A3424', '#7E4A30', '#E8508C'),
    (58, 13, '#1A1014', '#5A3424', '#3CC4BC'),
]


def watchers(im, art):
    for x, y, hair, skin, shirt in WATCHERS:
        sprite(im, WATCHER, {'h': hair, 's': skin, 'c': shirt, 'a': skin}, x, y)
        # the rail in front of their waists
        for xx in range(x - 1, x + 5):
            put(im, xx, y + 5, col('#2A2026'))
    return im


# ---- the old man on his balcony across the street, and his dog

BALCONY_Y = 35                     # the balcony's floor
OLD = ['.....yyy..', '...YYYYYYY', '....ssshh.', '...sesshh.', '....sssh..', '.....zs...', '....cccc..',
       '...acccc.w', '....cccc.w', '....ccccww', '..ttttttww', '.tt....t.w', '.t.....t.w', '.......w.w']
OLD_KEY = {'y': '#D8B060', 'Y': '#F6DC98', 's': '#7A4A34', 'z': '#5A3424', 'h': '#B8B4B0', 'e': '#140C0C',
           'a': '#7A4A34', 'c': '#9CCCEC', 't': '#3A3448', 'w': '#5A3020'}
SLIPPER = {0: [(0, 13), (1, 13), (2, 13)], 1: [(0, 12), (1, 13), (2, 13)]}     # flat / toe up
DOG = {   # c cream coat, E brown ears and tail, B brown head, n nose, o eye
    'left':  ['...EE..', '..BBBE.', 'ncoBB..', '..cccc.', '..ccccc', '..cccEE', '..c.c..'],
    'front': ['.E...E.', '.EBBBE.', '.BBBBB.', '..cnc..', '..ccc..', '.ccccc.', '.c...c.'],
    'right': ['..EE...', '.EBBB..', '..BBocn', '.cccc..', 'ccccc..', 'EEccc..', '..c.c..'],
    'back':  ['.E...E.', '.EBBBE.', '..BBB..', '..ccc..', '.ccEcc.', '.ccEcc.', '.c...c.'],
}
DOG_KEY = {'c': '#F2E4CA', 'E': '#7A3E22', 'B': '#A8643A', 'n': '#140A08', 'o': '#140A08'}


def balcony(im, t, art):
    """The balcony on the near house across the street: a stucco slab, the old man in his chair behind an iron
    rail, his slipper tapping the clave, and his small dog, who turns round once when the trumpets hit."""
    y0 = BALCONY_Y
    for y in range(y0 - 14, y0):                              # the shade under the balcony above
        for x in range(53, N):
            im[y, x] = im[y, x] * (.62 if y < y0 - 12 else .72)
    for x in range(45, N):                                    # the slab, edged in light stucco
        im[y0, x] = col('#F2B48C')
        im[y0 + 1, x] = col('#8A4A3C')
    sprite(im, OLD, OLD_KEY, 54, y0 - 14)
    for dx, dy in SLIPPER[slipper_up(t)]:
        put(im, 53 + dx, y0 - 14 + dy, col('#F04A44'))
    for y in range(y0 - 7, y0):                               # the dog's corner of the balcony, in shade
        for x in range(45, 54):
            im[y, x] = im[y, x] * .55
    sprite(im, DOG[dog_pose(t)], DOG_KEY, 46, y0 - 7)
    for x in range(45, N):                                    # the iron rail in front: a top bar and bars
        im[y0 - 3, x] = col('#2A2026')
        if x % 3 == 0:
            im[y0 - 2:y0, x] = col('#2A2026')
    return im


def slipper_up(t):
    """The clave's 2-3, two taps then three, on the beat's moments: the toe is up between taps."""
    return 0 if (t % 16) in (2, 4, 8, 11, 14) else 1


def dog_pose(t):
    turn = {8: 'front', 9: 'right', 10: 'back', 11: 'left'}
    return turn.get(t, 'left')


# ---- the couples behind, on the right: the same poses at a smaller size

def spin_pose(t, start):
    """A spin of four moments from `start`, ending open; the basic step otherwise."""
    i = (t - start) % STEPS
    if i < 8:
        return ['side_l', 'back', 'side_r', 'front', 'side_l', 'back', 'side_r', 'front'][i], 'up' if i % 4 != 1 else 'up_b'
    if i < 10:
        return 'fold', 'lower'
    return ('basic_a' if (i // 2) % 2 else 'basic_b'), ('basic_a' if (i // 2) % 2 else 'basic_b')


DRESS_A = ('#F6B53A', '#B06A1A', '#FFD878', '#FFF0C0')
SHIRT_A = ('#4A6AD8', '#2E44A0', '#8AA8F0')
DRESS_B = ('#3CC8B4', '#1C7A74', '#8CF0DC', '#D8FFF4')
SHIRT_B = ('#F2B23A', '#B87A1E', '#FFE08A')


DRESS_C = ('#F2E6D2', '#B8A48C', '#FFFCF0', '#FFFFFF')
SHIRT_C = ('#E85A48', '#A83A30', '#FF9A80')


def couples_behind(im, t, art):
    """Two couples on the right, each spinning on its own beat: the farther under the balcony, the nearer in front."""
    her, him = spin_pose(t, 14)
    im = man(im, 57.4, 48.6, him, .44, SHIRT_C, ('#8A5434', '#5E3622'), TROUSERS)
    im = woman(im, 61.2, 48.3, her, .44, DRESS_C, ('#C89068', '#946040'), HAIR, ('#E8403C', '#FF7060'))
    her, him = spin_pose(t, 20)
    im = man(im, 50.2, 56.6, him, .64, SHIRT_B, ('#6A4030', '#4A2A1E'), TROUSERS)
    im = woman(im, 55.8, 56.1, her, .64, DRESS_B, ('#D09A6C', '#9E6A44'), HAIR, ('#FF5C9C', '#FFA0C4'))
    return im


def moon(im):
    """A pale moon high between the near houses' roofs, with two flat craters to one side."""
    m = disc(32.5, 4.5, 3.6)
    im = over(im, m, col('#F4EED8'))
    im = over(im, m & (CX > 33.6), col('#D8D0B8'))
    for x, y in ((30, 3), (31, 6)):
        put(im, x, y, col('#DCD4BC'))
    halo = np.clip(1 - np.hypot(CX - 32.5, CY - 4.5) / 9, 0, 1) * .18 * ~m
    return im * (1 - halo[..., None]) + col('#BFE0DC') * halo[..., None]


# The front couple's story on the loop's 32 moments: (first moment, her pose, his pose)
STORY = [(0, 'front', 'up'), (1, 'side_l', 'up'), (2, 'back', 'up_b'), (3, 'side_r', 'up'), (4, 'front', 'up'),
         (5, 'side_l', 'up_b'), (6, 'fold', 'lower'), (8, 'stop', 'stop'), (12, 'basic_a', 'basic_a'),
         (14, 'basic_b', 'basic_b'), (16, 'basic_a', 'basic_a'), (18, 'basic_b', 'basic_b'),
         (20, 'basic_a', 'basic_a'), (22, 'basic_b', 'basic_b'), (24, 'prep', 'prep'), (26, 'prep', 'up'),
         (28, 'side_l', 'up'), (29, 'back', 'up_b'), (30, 'side_r', 'up'), (31, 'front', 'up'), (32, None, None)]


def story(t):
    for (a, her, him), (b, _, _) in zip(STORY, STORY[1:]):
        if a <= t < b:
            return her, him
    raise ValueError(t)


def raw_frame(k, art):
    t = tau(k)
    her, him = story(t)
    im = static(art)
    if art:
        im = moon(im)
    im = watchers(im, art)
    im = balcony(im, t, art)
    im = couples_behind(im, t, art)
    im = stage(im, art)
    im = band(im, t, art)
    near = her in ('stop', 'basic_a', 'basic_b')
    im = man(im, 32.0, 61, him)
    im = woman(im, 40.5 if near else 41.0, 60, her)
    return im


@functools.lru_cache(maxsize=None)
def _still_face():
    return raw_frame(0, False)


def frame(k, art):
    im = raw_frame(k, art)
    if not art:                                               # nothing beside the clock may change
        still = _still_face()
        im[:28, 10:55] = still[:28, 10:55]
    return {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


MOMENTS = (0, 4, 9, 12, 18, 27, 36, 42)

if __name__ == '__main__':
    for art in (False, True):
        found = string_crossings(art)
        print('art' if art else 'face', 'string crossings:', found or 'none')
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the night': SKY})
    if any(string_crossings(art) for art in (False, True)):
        problems = problems + ['strings cross']
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
