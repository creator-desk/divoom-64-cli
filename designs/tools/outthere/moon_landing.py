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
lander. A few slow floating steps; each boot presses its print fresh into the dust and lifts a small
puff that hangs and settles. The astronaut stops, turns, and looks up at the Earth for a long moment;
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
from outthere_kit import N, ease, glaze, mix, noise, ot  # noqa: E402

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
# and the turn to set out again. Walking poses alternate by tick.
P0, P1, BACK = 15.0, 28.0, 11.0
STORY = [(0, 'walk', 1, None), (6, 'stand', 1, P1), (7, 'turn', 1, P1), (8, 'look', 1, P1), (18, 'turn', 1, P1),
         (19, 'stand', -1, P1), (20, 'walk', -1, None), (27, 'stand', -1, BACK), (28, 'turn', -1, BACK),
         (29, 'stand', 1, BACK), (30, 'walk', 1, None)]
WALKS = [(0, 6, P0, P1), (20, 27, P1, BACK), (30, 32, BACK, P0)]   # (from tick, to tick, from place, to place)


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


# ---- the astronaut: sprites in letters, facing right, lit from the left. The last row is the boots'
# soles; the column marked in FEET is where the figure stands.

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
         '.ws.WWwwss..',
         '....WWw.ws..',
         '....WWw.ws..',
         '....WW..ss..',
         '...BBb..Bbb.']
SMALL = {
    'walk0': TORSO_BACK + ['...WWWWss...',
                           '..sWW..WWs..',
                           '.ss.....WWs.',
                           '.ss......Ws.',
                           '.kb......BBb'],
    'walk1': TORSO_BACK + ['...WWWWss...',
                           '...sWWWws...',
                           '...ss.WWs...',
                           '..ss..WW....',
                           '..kb..BBb...'],
    'walk2': TORSO_FORE + ['...WWWWss...',
                           '..WWW..ss...',
                           '.WWs....ss..',
                           '.Ws......ss.',
                           'BBb......kb.'],
    'walk3': TORSO_FORE + ['...WWWWss...',
                           '...WWWss....',
                           '...WW.ss....',
                           '..WW..ss....',
                           '..BBb.kb....'],
    'stand': TORSO_BACK + ['...WWWWss...',
                           '...WWWwss...',
                           '...WWw.ss...',
                           '...WWw.ss...',
                           '...BBb.kb...'],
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
             '....WWWw.ws..',
             '....WWWw.ws..',
             '....WWWw.ws..',
             '....WWW..ss..',
             '...BBBb..Bbb.']
BIG = {
    'walk0': BIG_BACK + ['....WWWWwss...',
                         '...sWWW..WWs..',
                         '..ss.....WWs..',
                         '.ss.......WWs.',
                         '.kbb......BBBb'],
    'walk1': BIG_BACK + ['....WWWWwss...',
                         '....sWWWWws...',
                         '....ss..WWs...',
                         '...ss...WW....',
                         '...kbb..BBBb..'],
    'walk2': BIG_FORE + ['....WWWWwss...',
                         '...WWW...ss...',
                         '..WWs.....ss..',
                         '.WWs.......ss.',
                         'BBBb.......kbb'],
    'walk3': BIG_FORE + ['....WWWWwss...',
                         '....WWWWss....',
                         '....WW..ss....',
                         '...WW...ss....',
                         '..BBBb.kbb....'],
    'stand': BIG_BACK + ['....WWWWwss...',
                         '....WWWw.ss...',
                         '....WWWw.ss...',
                         '....WWWw.ss...',
                         '....BBBb.kbb..'],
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


def figure(pl, t):
    """The astronaut at tick t: {(x, y): colour}, the feet's place, and each pixel's height for the shadow."""
    pose, way = pose_of(t)
    s = place_of(t) + pl.ahead
    x, y, _, _ = at(pl.art, s)
    sheet, feet, gl = (BIG, BIG_FEET, BIG_GLINT) if pl.big else (SMALL, SMALL_FEET, SMALL_GLINT)
    lift = 0
    if pose == 'walk':
        pose = 'walk%d' % (int(t) % 4)
        lift = int(t) % 2
    rows = sheet[pose]
    px, high = {}, {}
    fx, fy = math.floor(x + 0.5), math.floor(y + 0.5)
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == '.':
                continue
            if way < 0:
                i, c = len(row) - 1 - i, SWAP.get(c, c)
                xx = fx - (len(row) - 1 - feet) + i
            else:
                xx = fx - feet + i
            yy = fy - (len(rows) - 1 - j) - lift
            px[(xx, yy)] = COL[c]
            high[(xx, yy)] = len(rows) - 1 - j + lift
    if pose == 'look':
        v = glint(t)
        gx = fx - feet + gl[0] if way > 0 else fx + feet - gl[0]
        gy = fy - (len(rows) - 1 - gl[1])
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


# ---- the bootprints: a print every 2.4 px along the trail, left and right of it by turns

STRIDE = 2.8


def stepped_at(s):
    """The tick at which the astronaut last pressed the print at place s, walking either way."""
    times = []
    for a, b, sa, sb in WALKS:
        lo, hi = min(sa, sb), max(sa, sb)
        if lo - 1 <= s <= hi + 1:
            u = (s - sa) / (sb - sa)
            times.append(a + (b - a) * max(0.0, min(1.0, u)))
    return times


def prints(f, pl, t):
    n = 0
    s = 1.2
    while True:
        x, y, dx, dy = at(pl.art, s)
        if y > N + 1:
            break
        side = 1 if n % 2 else -1
        x, y = x - dy * 0.9 * side, y + dx * 0.9 * side
        fresh = 0.0
        for when in stepped_at(s - pl.ahead):
            age = (t - when) % TICKS
            if 0 <= age < TICKS:
                fresh = max(fresh, 1 - ease(age / 22))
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
        s += STRIDE
        n += 1


def puffs(f, pl, t):
    """A small slow puff of dust behind each boot that pushes off: it hangs, swells and settles."""
    for a, b, sa, sb in WALKS:
        for i in range(b - a):
            when = a + i
            if when % 2:
                continue            # a boot pushes off on every second tick
            age = (t - when) % TICKS
            if age > 6.5:
                continue
            s = sa + (sb - sa) * i / (b - a) + pl.ahead
            x, y, dx, dy = at(pl.art, s)
            back = -1 if sb > sa else 1
            cx = x + back * 2.2 * abs(dx) * (1 if sb > sa else 1)
            u = age / 6.5
            ok.soft_disc(f, cx + back * 1.2 * u, y - 0.8 - 2.2 * math.sin(math.pi * min(1.0, u * 1.1) * 0.75) + 0.6 * u,
                         0.9 + 1.6 * u, '#E6E0D4', 0.8 * ease(age / 1.4) * (1 - ease((u - 0.35) / 0.65)), 1.6)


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
    return f


if __name__ == '__main__':
    problems, code = ok.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    keys = (0, 6, 10, 15, 21, 28, 36, 43)
    for version in ('face', 'art'):
        ok.key_frames(SLUG, keys, version)
        ok.every_frame(SLUG, version)
    ok.panel_view(SLUG, keys)
    ok.finish(problems, code)
