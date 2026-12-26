"""moon-landing: One Small Step, a design of Days to Mark for 2027-07-20, drawn with the Film III kit.

The day. The anniversary of the first Moon landing, on 1969-07-20. A quiet picture of the real place,
not science fiction: no agency's logo, mission patch, flag, name or lettering anywhere.

The picture. A black sky over a gently curved grey horizon, with no stars to speak of: the sunlit
ground outshines them, and only two or three very faint ones show high up. The Earth hangs in it, small and
bright, a blue-and-white disc lit on one side. The sun is low on the left, so everything casts a long
low shadow to the right. On the left stands a lunar lander of the general 1960s kind, drawn from its
shapes and not from one craft: a gold-foiled lower stage on four splayed legs with round pads, a
ladder down the front leg, and an angular grey cabin with dark windows and a small dish. A line of
bootprints runs from the foot of the ladder towards us. One astronaut in a white suit, with a
backpack and a gold visor, walks on it.

Face and art. On the face the clock and the date stand on the still black sky, the Earth keeps to the
right-hand column, and the horizon, the lander and the astronaut lie below row 28. In the art version
the Earth is larger and higher, the horizon higher, and the lander and the astronaut larger.

The loop, 48 frames at 200 ms. Frame 0: the astronaut is mid-step on the trail, walking out from the
lander. A few slow steps, each as long as the body travels in it: a planted boot stays on its pixels while
the body passes over it, and the other swings through a pixel above the dust. Each boot presses its print
fresh into the dust, only where it stood, and lifts a small puff that hangs and settles as it leaves. The way
back treads the same prints. The astronaut stops, turns, and looks up at the Earth for a long moment;
the visor takes a soft blue glint. Then the walk goes on, back along the trail towards the lander,
and the astronaut turns once more to set out again where the loop began. The trail is always there,
from earlier walks; a print that a boot has just pressed is crisper and darker, and softens again
over the loop.

How it is kept calm. Everything moves on one shared beat of three frames, two that may change and a
third that holds, so nothing can flip there and back inside 0.6 s. The glint and the puffs swell and
fade over several beats. Nothing twinkles.
"""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outthere_kit as ok  # noqa: E402
from outthere_kit import N, ease, glaze, mix, noise, ot, rgb  # noqa: E402

SLUG = 'moon-landing'
FRAMES, SPEED = 48, 200
TICKS = 32                 # the beat: 48 frames make 32 ticks
META = {"title": "One Small Step", "category": "holiday",
        "description": "An astronaut walks a line of bootprints in the grey dust beside a lunar lander, and stops "
                       "to look up at the small blue Earth over the horizon. #moonlanding #space #pixelart"}

ok.register_ramps({name: ok.make_ramp(keys) for name, keys in {
    'ot_moon_dust': ['#0C0C10', '#26262C', '#48474C', '#727074', '#A29E9A', '#CFCAC0', '#EEEAE0'],
    'ot_moon_gold': ['#2A1606', '#6A3C0E', '#B07418', '#E0AE38', '#F8DC84', '#FFF6CC'],
}.items()})


def beat(k):
    """The shared beat: frame k's tick, 0 to 31, which changes on two frames of three and holds on the third."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- where things are

class Place:
    """earth: (x, y, radius); hor: the horizon's row at its middle and how far it falls at the edges;
    base: the ground row under the lander's middle and its column; ls: the lander's scale;
    path: the trail from the foot of the ladder towards us, as (x, row) points; big: the larger astronaut."""

    def __init__(self, art):
        self.art = art
        if art:
            self.earth = (46.0, 12.0, 8.4)
            self.hor = (25.0, 2.4)
            self.base, self.ls = (15, 46), 1.32
            self.path = [(15, 48.0), (17, 50.6), (22, 53.0), (29, 55.0), (37, 56.8), (45, 59.0), (53, 61.8), (61, 64.6), (68, 67)]
            self.big = True
            self.ahead = 4.0          # the walk lies this much further along the trail
            self.stars = [(6, 3, 0.30), (27, 6, 0.22), (60, 3, 0.18)]
        else:
            self.earth = (58.6, 12.4, 5.3)
            self.hor = (30.0, 2.2)
            self.base, self.ls = (12, 46), 1.0
            self.path = [(12, 47.6), (14.5, 50.0), (20, 52.2), (27, 54.0), (35, 55.8), (43, 57.8), (51, 60.4), (59, 63.4), (66, 66)]
            self.big = False
            self.ahead = 0.0
            self.stars = [(4, 4, 0.28), (8, 14, 0.2)]

    def horizon(self, x):
        mid, fall = self.hor
        return mid + fall * ((x - 31.5) / 32) ** 2


PLACES = {art: Place(art) for art in (False, True)}


@functools.lru_cache(maxsize=None)
def trail(art):
    """The trail as evenly spaced points: [(x, y)] every half pixel along the path."""
    pts = ok.curve(PLACES[art].path, 24)
    out, run = [pts[0]], 0.0
    for a, b in zip(pts, pts[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        run += d
        while run >= 0.5:
            run -= 0.5
            t = 1 - run / d if d else 1
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def at(art, s):
    """The point s px along the trail from the foot of the ladder, and the trail's heading there."""
    pts = trail(art)
    i = max(0, min(len(pts) - 2, int(s * 2)))
    (xa, ya), (xb, yb) = pts[i], pts[i + 1]
    u = s * 2 - i
    d = math.hypot(xb - xa, yb - ya) or 1
    return xa + (xb - xa) * u, ya + (yb - ya) * u, (xb - xa) / d, (yb - ya) / d


# ---- the story, in ticks

# (from tick, pose, facing, trail place): the walk out, the stop and the long look up, the walk back,
# and the turn to set out again. Walking poses alternate by tick, one with both boots down and one passing.
P0, P1, BACK = 15.25, 28.0, 11.0
STORY = [(0, 'walk', 1, None), (6, 'stand', 1, P1), (7, 'turn', 1, P1), (8, 'look', 1, P1), (18, 'turn', 1, P1),
         (19, 'stand', -1, P1), (20, 'walk', -1, None), (27, 'stand', -1, BACK), (28, 'turn', -1, BACK),
         (29, 'stand', 1, BACK), (30, 'walk', 1, None)]
WALKS = [(0, 6, P0, P1), (19, 27, P1, BACK), (30, 32, BACK, P0)]   # (from tick, to tick, from place, to place)


def place_of(t):
    """Where the astronaut stands at tick t (0 to 31, may be fractional) along the trail."""
    for a, b, sa, sb in WALKS:
        if a <= t <= b:
            return sa + (sb - sa) * (t - a) / (b - a)
    return [v for f, _, _, v in STORY if f <= t and v is not None][-1]


def pose_of(t):
    step = [(f, p, d) for f, p, d, _ in STORY if f <= t][-1]
    return step[1], step[2]


def glint(t):
    """The Earth's blue in the visor while the astronaut looks up."""
    return ok.swell(t, 8.5, 11.5, 15.5, 18.5)


# ---- what stands still: the sky, the Earth, the ground

SKY = [(0, '#020205'), (63, '#05060C')]


def earth(f, pl):
    cx, cy, r = pl.earth
    spots = ok.ball(cx, cy, r, sun=(-1.0, 0.1, 0.06), roll=18, pitch=-12, turn=1.1, dusk=0.22)

    def skin(lon, lat):
        sea = mix('#1E58B8', '#2E7CD4', 0.5 + 0.5 * math.sin(lat * 2))
        land = ok.wrapped(lon, lat, 1, cells=3, tall=1.6, octaves=2, seed=5)
        if land > 0.6:
            sea = mix('#5C7C48', '#B09468', min(1.0, (land - 0.6) * 4))
        cloud = ok.wrapped(lon, lat, 1, cells=5, tall=4.0, octaves=3, seed=9)
        polar = ease((abs(lat) - 1.05) / 0.3)
        return mix(sea, '#F4F8FC', max(polar, ease((cloud - 0.5) / 0.16) * 0.9))
    ok.air(f, cx, cy, r, '#5C9CF0', 0.55, 2.2, sun=(-1.0, 0.1))
    ok.paint_ball(f, spots, skin, night='#050A1C', dark=0.86)


def ground_step(pl, x, y):
    """The dust's step on its ramp: bright and flat towards the horizon, a little darker towards us."""
    d = y - pl.horizon(x)
    s = 6.9 - 1.3 * ease(d / 18) - 0.4 * ease((d - 18) / 16)
    lump = noise(math.floor(x / 5 + y * 0.45), y // 2, 3)
    s += 0.5 * (lump > 0.7) - 0.5 * (lump < 0.12) * (d < 14)
    return s


# craters: (x, row, half width, half height); rocks: (x, row, size)
CRATERS = {False: [(51, 40, 5.5, 1.6), (22, 61, 6.0, 2.0), (4, 55, 3.6, 1.3), (40, 34.4, 3.0, 0.8)],
           True: [(52, 36, 7.0, 1.9), (22, 61.5, 6.5, 2.1), (4, 56, 4.0, 1.4), (38, 30, 3.6, 0.9)]}
ROCKS = {False: [(45, 45, 2), (60, 51, 2), (9, 61, 3), (33, 37, 1), (24, 41, 1), (57, 36, 1)],
         True: [(46, 42, 2), (61, 49, 2), (10, 61, 3), (33, 33, 1), (22, 38, 1), (58, 31, 1)]}


def crater(f, pl, cx, cy, rx, ry):
    """A shallow bowl lit from the left: its left inner wall in shadow, its right one in the sun."""
    for y in range(math.floor(cy - ry - 1), math.ceil(cy + ry + 2)):
        for x in range(math.floor(cx - rx - 2), math.ceil(cx + rx + 2)):
            if (x, y) not in f:
                continue
            u, v = (x - cx) / rx, (y - cy) / ry
            e = math.hypot(u, v)
            s = ground_step(pl, x, y)
            if e < 0.82:
                s += -2.4 * ease((-u + 0.1) / 0.5) + 0.7 * ease((u - 0.2) / 0.5) - 0.3
            elif e < 1.12:
                s += 1.0 if u < 0.3 else 0.3
            else:
                continue
            f[(x, y)] = ot('ot_moon_dust', round(s * 2) / 2)


def rock(f, x, y, size):
    px = {1: [(0, 0, 7.4), (1, 0, 4.6)],
          2: [(0, -1, 7.6), (1, -1, 6.0), (-1, 0, 7.0), (0, 0, 6.4), (1, 0, 4.4), (2, 0, 3.6)],
          3: [(0, -2, 8.0), (1, -2, 6.6), (-1, -1, 7.8), (0, -1, 7.0), (1, -1, 5.6), (2, -1, 4.2),
              (-1, 0, 6.6), (0, 0, 5.8), (1, 0, 4.4), (2, 0, 3.4), (3, 0, 3.0)]}[size]
    for i in range(size * 3 + 2):       # its long low shadow to the right
        q = (x + 1 + size + i, y)
        if q in f:
            f[q] = mix(f[q], '#101014', 0.75 * (1 - i / (size * 3 + 3)))
    for i, j, s in px:
        if (x + i, y + j) in f:
            f[(x + i, y + j)] = ot('ot_moon_dust', s)


@functools.lru_cache(maxsize=None)
def backdrop(art):
    pl = PLACES[art]
    f = ok.ground(SKY)
    for x, y, share in pl.stars:
        glaze(f, (x, y), '#C8D4F0', share)
    earth(f, pl)
    for x in range(N):
        h = pl.horizon(x)
        for y in range(N):
            d = y - h
            if d < -0.5:
                continue
            s = ground_step(pl, x, y)
            if d < 0.5:
                s = 7.6 if noise(x // 3, 0, 8) > 0.3 else 7.2     # the far edge, in the sun
            f[(x, y)] = ot('ot_moon_dust', round(s * 2) / 2)
    for c in CRATERS[art]:
        crater(f, pl, *c)
    for r in ROCKS[art]:
        rock(f, *r)
    lander_shadow(f, pl)
    return f


# ---- the lander, drawn in its own units: u to the right of its middle, v up from the ground

def lander_parts(pl):
    """{(x, y): colour} of the lander, and each pixel's height above the ground, for its shadow."""
    bx, by = pl.base
    s = pl.ls
    px = {}

    def spot(u, v):
        return math.floor(bx + u * s + 0.5), math.floor(by - v * s + 0.5)

    def put(u, v, c):
        px[spot(u, v)] = c

    def fill(pts, colour):
        """A polygon in lander units, coloured by colour(u, v)."""
        for x, y in ok.polygon([(bx + u * s, by - v * s) for u, v in pts]):
            c = colour((x - bx) / s, (by - y) / s)
            if c:
                px[(x, y)] = c

    def strut(u0, v0, u1, v1, c):
        (xa, ya), (xb, yb) = spot(u0, v0), spot(u1, v1)
        for q in ok.line(xa, ya, xb, yb):
            px[q] = c

    steel = lambda v: ot('ot_steel', v)
    # the side legs: a main strut to the stage's corner and a brace under it, the shaded one first
    strut(11.4, 0.6, 7.0, 6.8, steel(4.4))
    strut(11.4, 0.6, 5.6, 3.6, steel(3.6))
    strut(-11.4, 0.6, -7.0, 6.8, steel(7.0))
    strut(-11.4, 0.6, -5.6, 3.6, steel(5.8))

    def gold(u, v):
        fold = noise(math.floor(u * 0.9 + v * 0.5 + 20), math.floor(v * 0.7), 21)
        if u < -5.2:
            step = 7.4
        elif u > 5.2:
            step = 3.6
        else:
            step = 6.0 - 0.2 * u
        step += 1.3 * (fold > 0.8) - 0.9 * (fold < 0.22)
        if v > 10.0:
            step = 8.6 if u < 5.2 else 5.0       # the stage's top lip catches the sun
        return ot('ot_moon_gold', max(1.0, min(9.6, step)))
    fill([(-7.4, 4.2), (-7.4, 9.8), (-5.6, 10.9), (5.6, 10.9), (7.4, 9.8), (7.4, 4.2), (5.6, 3.2), (-5.6, 3.2)], gold)
    fill([(-5.0, 3.3), (5.0, 3.3), (3.8, 2.2), (-3.8, 2.2)], lambda u, v: ot('ot_moon_dust', 1.4))   # under the stage
    # the front leg, with the ladder beside it up to the porch
    strut(0.0, -0.8, 0.0, 3.4, steel(8.0))
    strut(2.2, -0.2, 2.2, 10.4, steel(5.0))
    for v in (0.8, 2.8, 4.8, 6.8, 8.8):
        put(1.1, v, steel(6.6))
    fill([(-1.4, 11.6), (3.4, 11.6), (3.4, 10.6), (-1.4, 10.6)], lambda u, v: steel(8.4 if v > 11.0 else 4.6))
    # the pads: round, flat feet
    for u, v, lit in ((-11.4, 0.3, 7.6), (11.4, 0.3, 5.0), (0.0, -1.2, 8.4)):
        for i in (-1, 0, 1):
            put(u + i / s, v, steel(lit - (1.2 if i > 0 else 0)))

    # the ascent stage: an angular grey cabin, lit from the left, with a tank on each side
    fill([(4.0, 11.0), (4.0, 16.8), (5.6, 17.6), (7.6, 16.4), (7.6, 11.0)], lambda u, v: steel(3.6 if v < 16.4 else 5.2))
    fill([(-8.4, 11.4), (-8.4, 15.4), (-7.4, 16.4), (-4.4, 16.4), (-4.4, 11.4)],
         lambda u, v: steel(9.2 if u < -7.4 or v > 15.6 else 8.0))
    fill([(-4.6, 11.0), (-4.6, 17.0), (-3.4, 18.4), (2.8, 18.4), (4.4, 17.0), (4.4, 11.0)],
         lambda u, v: steel(7.8 if v > 17.4 else 6.6 - 0.2 * u))
    fill([(-4.6, 11.0), (4.4, 11.0), (4.4, 11.9), (-4.6, 11.9)], lambda u, v: steel(3.4))       # a dark band at its foot
    fill([(-3.8, 17.4), (1.2, 17.4), (2.4, 15.8), (-3.8, 15.2)], lambda u, v: '#12161E')         # the window
    put(-3.0, 16.6, '#4A5868')
    fill([(-0.8, 12.0), (1.8, 12.0), (1.8, 14.4), (-0.8, 14.4)], lambda u, v: steel(5.6 if u < 1.2 else 4.8))   # the hatch
    fill([(-1.6, 18.2), (1.4, 18.2), (1.4, 19.8), (-1.6, 19.8)], lambda u, v: steel(8.4 if u < -0.2 else 6.0))   # the tunnel on top
    for u, v, c in ((-9.2, 16.6, 6.6), (-8.4, 16.6, 5.4), (8.4, 17.6, 4.2), (7.6, 17.6, 4.8)):    # thruster blocks
        put(u, v, steel(c))
    heights = {(x, y): by - y for x, y in px}
    return px, heights


def lander_shadow(f, pl):
    """The long low shadow to the right: every part of the lander laid along the ground."""
    _, high = lander_parts(pl)
    by = pl.base[1]
    dark = set()
    for (x, y), h in high.items():
        for sub in range(4):
            hh = max(0.0, h + sub / 4 - 0.4)
            dark.add((math.floor(x + 1.8 * hh + 0.5), math.floor(by - 0.22 * hh + 0.5)))
    for q in sorted(dark):
        if q in f and q[1] >= pl.horizon(q[0]) + 0.5:
            f[q] = mix(f[q], '#0A0A0E', 0.8)


def lander(f, pl):
    px, _ = lander_parts(pl)
    ok.lay(f, px)


# ---- the astronaut: sprites in letters, facing right, lit from the left. The last row is the
# hips; the column marked in FEET is where the figure stands. The legs are drawn under them, from the hips to
# wherever the boots stand.

COL = {'H': '#F6F4EE', 'h': '#C2C4CC', 'n': '#8C909E', 'V': '#F6CC5C', 'v': '#C88E2C', 'u': '#6C4818',
       'P': '#ECEAE2', 'p': '#B0B2BC', 'W': '#F0EEE8', 'w': '#CDCDD2', 's': '#9498A6', 'k': '#5E6270',
       'B': '#C4C4C8', 'b': '#62646E'}
# lit and shaded letters swap when the figure is mirrored, since the sun stays on the left
SWAP = {'H': 'h', 'h': 'H', 'P': 'p', 'p': 'P', 'W': 's', 's': 'W', 'B': 'b', 'b': 'B'}

HEAD = ['.....hHHh...',
        '....HHHHHh..',
        '..ppHHHHVVh.',
        '.PPPHHHVVVv.',
        '.PPPHHHVVvu.',
        '.PPPhHhhuuh.',
        '.PPpnhhhhn..']
TORSO_BACK = HEAD + ['.PPpWWWWWs..',
                     '.PPpWWWWWws.',
                     '.PPpWWWWwws.',
                     '.ppkWWWwss..',
                     '..kkWWwws...']
TORSO_FORE = HEAD + ['.PPpWWWWWs..',
                     '.PPpWWWWWWs.',
                     '.PPpWWWwsWW.',
                     '.ppkWWWwssWs',
                     '..kkWWwws...']
FRONT = ['.PWWWWWWWWs.',
         '.WWsWWWWWsWs',
         '.WWsWWWWwsWs',
         '.WW.WWWwws.s',
         '.ws.WWwwss..']
SMALL = {
    'back': TORSO_BACK + ['...WWWWss...'],
    'fore': TORSO_FORE + ['...WWWWss...'],
    'turn':  ['....hHHHh...',
              '...HHHHHHh..',
              '..HHVVVVVhh.',
              '.PHVVVVVVvh.',
              '.PHVVVVvvuh.',
              '.PHhuuuuuhh.',
              '.Pkhhhhhhhk.'] + FRONT,
    'look':  ['...hHHHHh...',
              '..HHVVVVVh..',
              '..HVVVVVVvh.',
              '.PHVVVVvvuh.',
              '.PHhvvuuuhh.',
              '.PHhhhhhhh..',
              '.Pkhhhhhhhk.'] + FRONT,
}
SMALL_FEET = 6
SMALL_GLINT = (6, 2)          # where the Earth shows in the visor of 'look'

BIG_HEAD = ['......hHHHh...',
            '.....HHHHHHh..',
            '....HHHHHHVVh.',
            '..ppHHHHHVVVv.',
            '.PPPHHHHVVVVu.',
            '.PPPHHHHVVvuu.',
            '.PPPHHHhhuuuh.',
            '.PPPphhhhhhn..']
BIG_BACK = BIG_HEAD + ['.PPPpnWWWWWs..',
                       '.PPPpWWWWWWws.',
                       '.PPPpWWWWWwws.',
                       '.PPPpWWWWwwss.',
                       '.pppkWWWWwss..',
                       '..kk.WWWwws...']
BIG_FORE = BIG_HEAD + ['.PPPpnWWWWWs..',
                       '.PPPpWWWWWWs..',
                       '.PPPpWWWWWWWs.',
                       '.PPPpWWWWwsWW.',
                       '.pppkWWWWwssWs',
                       '..kk.WWWwws...']
BIG_FRONT = ['.PWWWWWWWWWs.',
             '.WWsWWWWWWsWs',
             '.WWsWWWWWwsWs',
             '.WWsWWWWWwsWs',
             '.WW.WWWWwws.s',
             '.ws.WWWwwss..',
             '....WWWwss...']
BIG = {
    'back': BIG_BACK + ['....WWWWwss...'],
    'fore': BIG_FORE + ['....WWWWwss...'],
    'turn': ['.....hHHHh...',
             '....HHHHHHh..',
             '...HHVVVVVhh.',
             '..HVVVVVVVvh.',
             '.PHVVVVVVvuh.',
             '.PHvvvvvvuuh.',
             '.PHhuuuuuuhh.',
             '.Pkhhhhhhhhk.'] + BIG_FRONT,
    'look': ['....hHVVVh...',
             '...HHVVVVVh..',
             '..HVVVVVVVvh.',
             '..HVVVVVVvuh.',
             '.PHvvVVvvuuh.',
             '.PHhvvuuuuhh.',
             '.PHhhhhhhhh..',
             '.Pkhhhhhhhhk.'] + BIG_FRONT,
}
BIG_FEET, BIG_GLINT = 7, (6, 2)


# ---- the steps. Six places where a boot stands, 4 px apart, the right boot's and the left's by turns. The way
# out treads them from the first to the last, on the way back from the last to the first, so each keeps its boot.

HIPS = 4                      # how far the hips' row is above the ground


@functools.lru_cache(maxsize=None)
def treads(art):
    """[(x of the boot's middle, row)] of the six places, from the lander outwards."""
    x, y, _, _ = at(art, BACK + PLACES[art].ahead)
    x, y = math.floor(x + 0.5) - 2, math.floor(y + 0.5)
    return [(x + 4 * i, y + min(i, 4)) for i in range(6)]


def footing(t):
    """What the boots do at tick t: ({boot: place or None in the air}, the place it swings from), boot 0 the
    right one and boot 1 the left. Each boot stands on the places of its own number, even or odd."""
    t = int(t)
    if 19 <= t < 28:                      # the way back, from tick 19
        i = t - 19
        rear, lead = 5 - i // 2, 4 - i // 2
    else:                                 # the way out, from tick 30, and the long look at its end
        i = max(0, t - 30) if t >= 28 else min(8, t + 2)
        rear, lead = i // 2, i // 2 + 1
    return {rear % 2: None if i % 2 else rear, lead % 2: lead}, rear


# A leg by its rows under the hips: where it starts, in px in front of the body's middle (minus: behind). The last
# row is the boot's, three wide. Seen from the side, by the leg's part in the step and its rows.
LEGS = {('rear', 3): (-1, -2, -3), ('rear', 4): (-2, -2, -3, -3), ('rear', 5): (-2, -2, -3, -3, -3),
        ('lead', 3): (1, 1, 1), ('lead', 4): (0, 2, 1, 1), ('lead', 5): (0, 1, 1, 1, 1),
        ('stance', 6): (-1, -1, -1, -1, -1, -1), ('swing', 5): (0, 2, 2, 1, 1)}
# the tones of a leg and its boot from the left, the near one's and then the far one's, a step darker
TONES = (('WWw', 'BBb'), ('pps', 'ssk'))


def legs(pl, t, pose, way, fx, hips):
    """[(x, y, letter, the row of the ground under that boot)], the far leg first."""
    out = []
    thick = 2 + pl.big
    spots, _ = footing(t)
    if pose in ('turn', 'look'):          # from the front: a dark gap from the crotch to the boots
        tones = (('WWw' if pl.big else 'Ww', 'BBb'), ('ww' if way > 0 else 'ss', 'BBb'))
        lows = [treads(pl.art)[spots[boot]][1] for boot in (0, 1)]
        for boot, (cloth, sole) in enumerate(tones):
            for y in range(hips + 1, lows[boot]):
                x0 = fx + (-len(cloth) if boot == 0 else 1)
                out += [(x0 + i, y, c, lows[boot]) for i, c in enumerate(cloth)]
            x0 = fx + (-3 if boot == 0 else 1)
            out += [(x0 + i, lows[boot], c, lows[boot]) for i, c in enumerate(sole)]
        return out + [(fx, y, 'k', lows[0]) for y in range(hips + 1, lows[0] + 1)]
    near = 0 if way > 0 else 1
    for boot in (1 - near, near):
        cloth, sole = TONES[0 if boot == near else 1]
        spot = spots[boot]
        if spot is None:
            part, low = 'swing', treads(pl.art)[spots[1 - boot]][1]
            rows = low - 1 - hips
        else:
            x, low = treads(pl.art)[spot]
            rows, ahead = low - hips, (x - fx) * way
            part = 'stance' if ahead == 0 else 'lead' if ahead > 0 else 'rear'
        for j, start in enumerate(LEGS[part, rows]):
            last = j == rows - 1
            wide = 3 if last else thick
            x0 = fx + start if way > 0 else fx - start - wide + 1
            shades = sole if last else cloth[-wide:]
            out += [(x0 + i, hips + 1 + j, c, low) for i, c in enumerate(shades)]
    return out


def figure(pl, t):
    """The astronaut at tick t: {(x, y): colour}, the feet's place, and each pixel's height for the shadow."""
    pose, way = pose_of(t)
    s = place_of(t) + pl.ahead
    x, y, _, _ = at(pl.art, s)
    sheet, feet, gl = (BIG, BIG_FEET, BIG_GLINT) if pl.big else (SMALL, SMALL_FEET, SMALL_GLINT)
    fx, fy = math.floor(x + 0.5), math.floor(y + 0.5)
    hips = fy - HIPS
    rows = sheet['back' if pose == 'stand' else pose if pose != 'walk' else 'back' if int(t) % 4 < 2 else 'fore']
    if None in footing(t)[0].values():
        hips -= 1                         # over the standing boot the body rises a pixel
    elif t == 30:
        hips += 1                         # knees bent, to set out
    px, high = {}, {}
    for xx, yy, c, low in legs(pl, t, pose, way, fx, hips):
        px[(xx, yy)] = COL[c]
        high[(xx, yy)] = low - yy
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == '.':
                continue
            if way < 0:
                i, c = len(row) - 1 - i, SWAP.get(c, c)
                xx = fx - (len(row) - 1 - feet) + i
            else:
                xx = fx - feet + i
            yy = hips - (len(rows) - 1 - j)
            px[(xx, yy)] = COL[c]
            high[(xx, yy)] = fy - yy
    if pose == 'look':
        v = glint(t)
        gx = fx - feet + gl[0] if way > 0 else fx + feet - gl[0]
        gy = hips - (len(rows) - 1 - gl[1])
        for q, share in (((gx, gy), 0.85), ((gx - way, gy), 0.4)):
            if q in px:
                px[q] = mix(px[q], '#7CC4FF', share * v)
    return px, high, (fx, fy)


def figure_shadow(f, pl, high, feet):
    fx, fy = feet
    for (x, y), h in high.items():
        g = fy + (y - fy + h) * 0.2
        q = (math.floor(x + 1.75 * h + 0.5), math.floor(g - 0.24 * h + 0.5))
        for r in (q, (q[0] - 1, q[1])):
            if r in f and r[1] >= pl.horizon(r[0]) + 0.5:
                f[r] = mix(f[r], '#0A0A0E', 0.7)


# ---- the bootprints: on the walk one under each place where a boot stands; before and beyond it the older trail,
# a print every 2.8 px, left and right of it by turns

STRIDE = 2.8


def lifted(i):
    """The ticks at which a boot leaves place i: on the way out, on the way back."""
    return [t for t in range(TICKS) if None in footing(t)[0].values() and footing(t)[1] == i]


def freshness(i, t):
    """1 while a boot stands on place i and just after, then softening over the loop."""
    if i in footing(t)[0].values():
        return 1.0
    return max([1 - ease(((t - when) % TICKS) / 22) for when in lifted(i)])


def older(pl):
    """The prints of earlier walks, [(x, y)], those left out where the astronaut now treads."""
    walk = treads(pl.art)
    out, n, s = [], 0, 1.2
    while True:
        x, y, dx, dy = at(pl.art, s)
        if y > N + 1:
            return out
        side = 1 if n % 2 else -1
        x, y = x - dy * 0.9 * side, y + dx * 0.9 * side
        if x < walk[0][0] - 3 or x > walk[-1][0] + 2:
            out.append((x, y))
        s += STRIDE
        n += 1


def prints(f, pl, t):
    marks = [(x, y, 0.0) for x, y in older(pl)]
    marks += [(x - 1, y, freshness(i, t)) for i, (x, y) in enumerate(treads(pl.art))]
    for x, y, fresh in marks:
        near = (y - pl.horizon(x)) / 30            # 0 far, 1 near: prints grow towards us
        w = 3 if near > 0.95 else 2 if near > 0.4 else 1
        qx, qy = math.floor(x + 0.5), math.floor(y + 0.5)
        dark, rim = 0.46 + 0.44 * fresh, 0.22 + 0.5 * fresh
        for i in range(w):
            q = (qx + i, qy)
            if q in f:
                f[q] = mix(f[q], '#0E0E12', round(dark * 12) / 12)
        for r, share in (((qx + w, qy), rim), ((qx + w - 1, qy + 1), rim * 0.6)):
            if r in f:
                f[r] = mix(f[r], '#F6F2E8', round(share * 12) / 12)


def puffs(f, pl, t):
    """A small slow puff of dust where a boot has just left the ground: it hangs, swells and settles."""
    for i, (x, y) in enumerate(treads(pl.art)):
        for when in lifted(i):
            age = (t - when) % TICKS
            if age > 6.5:
                continue
            back = -1 if when < 7 or when > 27 else 1
            u = age / 6.5
            ok.soft_disc(f, x + back * (0.6 + 1.2 * u), y - 0.8 - 2.2 * math.sin(math.pi * min(1.0, u * 1.1) * 0.75) + 0.6 * u,
                         0.9 + 1.6 * u, '#E6E0D4', 0.8 * ease(age / 1.4) * (1 - ease((u - 0.35) / 0.65)), 1.6)


# ---- the approved picture's colours. The kit fits a palette at every build, so an astronaut drawn again would shift
# the sky and the dust by a level. These are the colours the approved picture was fitted to; every colour takes the
# nearest of them, but for the few in ODD, which the fit had put in the next one.

PALETTE = """
020205 030307 030408 070910 080C17 081022 09152E 0A0A0E 0A1833 0B101A 0B1C3C 0C1528 0C1E43 0D0D11 0F1B34
0F264A 101823 112E60 12161E 121C2D 141418 143561 14366A 143671 152136 161E27 163F83 19181C 19458D 1A2236
1A2940 1A407D 1B212E 1B2727 1B4880 1B4B9C 1C50A3 1C52AB 1D1D20 1D304A 1D4C87 1E395B 1E406B 1E54A4 1E58B8
20437A 204A7C 212737 213655 213D66 215BB1 222125 2260BE 233D5F 242427 244A8A 2466C3 252E41 25312C 262B38
28282C 283334 283D5A 2860A1 286DC8 294973 296AB5 296EBD 2C2E38 2C77D0 2D2D30 2E415F 2F5EAC 306FC6 313F32
323E54 333235 33394A 346CB2 364458 365074 366BC1 38373B 3970C3 3B6BAE 3C3F4A 3C659A 3F526E 3F73C5 403F44
407DCE 416087 454445 45583B 4671B4 4676C5 474649 474F52 475364 486FAE 4980CE 4B5972 4C5869 4D4C51 4E4D4E
505C6D 546454 565555 56667D 577345 586676 59575C 5D6A7B 5E6270 5E7C48 5E96DA 5F7189 605E60 616F7F 62646E
636166 646872 667384 669ADB 676568 68768C 687F4D 6A7888 6B8352 6C4818 6E8761 6F6D6C 6F7C8C 727074 728657
748290 767B84 76A2DD 779BD5 798695 7A7776 7CACE3 7E8B99 807E80 825012 83909D 83A5D9 848283 85B3E6 888687
8894A1 8C909E 8D9AA6 8EC5E7 8F8C8B 929EAA 949190 9498A6 96C6DC 97A2AE 9A9694 9CA8B2 9D9A96 9F9C9A 9FC2EA
A1ADB6 A26916 A3B1C5 A4A9AF A5A19D A5B79D A6B2BA A9B3C1 AAB6BD ABA7A2 ABB9A0 ADB3B6 AFC5E7 B0B2BC B1AEAA
B1BCC2 B6B1AB B6C1C6 B8B4AD BAB7B3 BACDEA BBB7AF BC8220 BCC6D3 BEC6C2 BED5F0 C1BCB5 C2C4CC C2CBCE C4C4C8
C5C99D C68E26 C6C1B8 C6D6EE C88E2C C99229 CBC8C1 CDCDD2 CDD5E3 CE982C D0CCC4 D0E0F3 D29C2E D4DCD8 D5A131
D7E2F0 D9A533 D9D5CE D9DFDF DAE7F6 DCAA36 DECA7D DFEAF7 E0AE38 E3B340 E5B747 E6BA4C E9BF54 EBC45C ECEAE2
F0CC69 F0EEE8 F1CE6D F3D375 F4D57A F6CC5C F6F4EE F7DA80 F8DD87 F9E08E FBE59C
"""
ODD = """
020306:030307 09142A:09152E 091531:0A1833 030308:030408 9E9B98:9F9C9A EEECE5:F0EEE8 363537:38373B
A9A59D:ABA7A2 94908A:8F8C8B B0ACA3:B1AEAA 090B11:0A0A0E B6B2AE:B6B1AB
"""


@functools.lru_cache(maxsize=None)
def approved(colour):
    odd = dict(pair.split(':') for pair in ODD.split())
    c = colour.lstrip('#').upper()
    near = [rgb('#' + p) for p in PALETTE.split()]
    r, g, b = rgb(colour)
    best = min(near, key=lambda q: (q[0] - r) ** 2 + (q[1] - g) ** 2 + (q[2] - b) ** 2)
    return '#' + odd[c] if c in odd else '#%02X%02X%02X' % tuple(best)


def frame(k, art):
    pl = PLACES[art]
    t = beat(k)
    f = dict(backdrop(art))
    prints(f, pl, t)
    px, high, feet = figure(pl, t)
    figure_shadow(f, pl, high, feet)
    lander(f, pl)
    ok.lay(f, px)
    puffs(f, pl, t)
    return {q: approved(c) for q, c in f.items()}


if __name__ == '__main__':
    problems, code = ok.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    keys = (0, 6, 10, 15, 21, 28, 36, 43)
    for version in ('face', 'art'):
        ok.key_frames(SLUG, keys, version)
        ok.every_frame(SLUG, version)
    ok.panel_view(SLUG, keys)
    ok.finish(problems, code)
