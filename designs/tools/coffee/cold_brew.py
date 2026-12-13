"""cold-brew: a big round-shouldered jar of cold brew on a white-painted windowsill, in full summer sun. The sun
stands high behind the jar, to the left: the coffee is nearly black at its core and burns amber and dark honey
towards its sides and foot, and it throws a long patch of rippling amber light across the sill. Clear ice floats at
the top. Beside the jar stand a tall glass of the coffee over ice and a small blue milk jug, with a striped cloth, two
coffee beans and a sprig of mint in front. Outside, out of focus, is a garden under a clear sky.

The story, once a loop (48 frames, all change on even ones, so 24 poses of 0.4 s; p is the pose):
  p 0-4    a hand with a rolled sleeve sets down a fresh glass: ice, and dark coffee to the half
  p 4-9    one bead of water on the jar swells, lets go, gathers two others and leaves a clear, glowing track
  p 7-12   an ice cube in the jar settles with a small turn, the others shift, the surface tilts and steadies
  p 9-17   the hand tips the jug over the glass; the milk blooms down through the coffee in slow clouds
  p 17-20  quiet: the clouds soften to a warm tan, the jar's track mists over, and its ice floats back up
  p 20-23  the hand takes the finished drink away, and the sill is empty until the next one

The face has the jar below the date. The art version's jar is half as tall again and fills the window."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coffee_kit as ck  # noqa: E402
from coffee_kit import C, rgb, hexc  # noqa: E402

SLUG = 'cold-brew'
N, POSES = 48, 24
META = {"title": "Cold Brew", "category": "everyday",
        "description": "A jar of cold brew glows amber on a sunny windowsill as milk blooms through a glass of iced "
                       "coffee. #coldbrew #coffee #pixelart"}
TEXT = ('#0A1840', '#5C0A38')


def col(h):
    return np.array(rgb(h), float)


def cols(*hs):
    return [col(h) for h in hs]


# ---- colours, shadow to full light

COFFEE = cols('#170708', '#280C09', '#40130A', '#621F0B', '#8A300D', '#B44A10', '#D96C16', '#F09228', '#FCB746', '#FFD873', '#FFF0B4')
PATCH = cols('#B8500F', '#CF6A14', '#E2831E', '#F09C30', '#F9B64A', '#FFCF70', '#FFE59E', '#FFF6D2')
SILL = cols('#A9A6C8', '#C2C0DA', '#D9D6E6', '#EDE8EA', '#FAF4EA', '#FFFCF2')
ICE = cols('#5C93B8', '#86B8D4', '#AAD4E8', '#CBE9F4', '#E8F8FC', '#FFFFFF')
GOLD, AMBER = col('#FFD68A'), col('#E0862C')
GLASS = cols('#47707E', '#7BA6AE', '#B2D4D6', '#DDF0EE', '#FFFFFF')
MILK = cols('#2C0F09', '#4A1E10', '#6E381E', '#945A34', '#B57E50', '#CE9E70', '#E2BC92', '#F3DCBC', '#FFF6E6')
JUG = cols('#1E3C78', '#2E5AA0', '#4480C6', '#6AA6DE', '#A0CEF0', '#E4F6FF')
SKIN = cols('#6E3420', '#9A5232', '#C07648', '#DC9A66', '#F2BE8C')
SLEEVE = cols('#A83A44', '#D25A54', '#F08468', '#FFB08C')
WHITE, CREAM = col('#FFFFFF'), col('#FFF8EA')


def step(ramp, s):
    return ramp[max(0, min(len(ramp) - 1, int(math.floor(s + .5))))]


def mixc(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def key(p, *stops):
    """The value at pose p along stops (pose, value), easing from one to the next."""
    if p <= stops[0][0]:
        return stops[0][1]
    for (p0, a), (p1, b) in zip(stops, stops[1:]):
        if p <= p1:
            return a + (b - a) * ease((p - p0) / (p1 - p0))
    return stops[-1][1]


def bump(x, mid, width):
    return math.exp(-((x - mid) / width) ** 2)


def dot(im, x, y, c):
    x, y = int(math.floor(x + .5)), int(math.floor(y + .5))
    if 0 <= x < 64 and 0 <= y < 64:
        im[y, x] = c


# ---- where things stand

class Plan:
    """The jar, the tall glass and the jug in each version."""

    def __init__(self, art):
        self.art = art
        # the jar: middle column, half-width, rim row, foot row, the coffee's surface
        self.cx, self.r, self.rim, self.foot, self.surf = (21, 18, 8, 54, 23) if art else (20, 14, 28, 54, 37)
        self.neck = .70
        self.lip = 3                                   # rows of rolled rim
        self.throat = 2                                # rows of neck under it
        self.shoulder = 11 if art else 7
        # the tall glass: middle, half-width, rim, foot, the coffee's surface before and after the milk
        self.gx, self.gr, self.grim, self.gfoot = (48, 7, 25, 55) if art else (45, 7, 35, 55)
        self.glow, self.ghigh = (40, 34) if art else (46, 42)
        # the jug: its middle at rest, and where it pours
        self.jug, self.pour = (58, 54), ((57, 16) if art else (57, 33))

    def half(self, y):
        """The jar's half-width at row y, or 0 off it."""
        r, n = self.r, self.r * self.neck
        a, b = self.rim + self.lip, self.rim + self.lip + self.throat
        if y < self.rim or y > self.foot:
            return 0
        if y < a:
            return n + (1 if y != self.rim else 0)
        if y < b:
            return n - .4
        if y < b + self.shoulder:
            t = (y - b + .6) / self.shoulder
            return n + (r - n) * math.sqrt(max(0, 1 - (1 - min(1, t)) ** 2))
        up = self.foot - y
        return r - (4, 2, 1, .6)[up] if up < 4 else r


PLANS = {art: Plan(art) for art in (False, True)}


# ---- outside the window, out of focus

SKY = ((0, '#A8DCF6'), (14, '#C0E8F8'), (26, '#DDF4F2'), (40, '#F0F8DC'))
# soft rounds of garden: x, y, radius, colour. Further ones first.
GARDEN = ((6, 38, 15, '#B4DC9C'), (27, 41, 14, '#C0E29C'), (46, 39, 12, '#A8D690'), (63, 35, 14, '#8CC87C'),
          (14, 48, 12, '#86C468'), (36, 49, 11, '#94CC6C'), (57, 49, 11, '#6EB45E'), (2, 50, 10, '#5FA858'),
          (40, 42, 3.4, '#F8A6BC'), (36, 46, 2.6, '#FBC0C8'), (60, 44, 3.0, '#FFE070'), (55, 40, 2.4, '#FFE88C'),
          (1, 40, 3.0, '#F8A6BC'))


def outside(art):
    a = np.zeros((64, 64, 3))
    for y in range(64):
        for (y0, c0), (y1, c1) in zip(SKY, SKY[1:]):
            if y0 <= y <= y1:
                a[y, :] = mixc(col(c0), col(c1), (y - y0) / (y1 - y0))
        if y > 40:
            a[y, :] = col(SKY[-1][1])
    yy, xx = np.mgrid[0:64, 0:64]
    for x, y, r, c in GARDEN:
        if art:                                         # the art version's garden stands taller
            y -= 11 if r > 5 else 12
            r *= 1.12
        d = np.hypot(xx - x, yy - y)
        soft = 1.6 if r < 5 else 2.6
        t = np.clip((r + soft - d) / (2 * soft), 0, 1)
        a += (col(c) - a) * (t * t * (3 - 2 * t) * (.85 if r < 5 else .9))[..., None]
    return np.round(a / 5) * 5


# ---- the window's frame and the sill

RAIL, SILL_Y = 44, 48


def sill(im, plan):
    """White-painted wood: the frame's left post, its bottom rail, and the broad sill running to the viewer."""
    for y in range(64):
        for x in range(64):
            if y >= SILL_Y:
                s = 4.7 if y > SILL_Y else 3.2
                s -= .55 * (x < 4 and y < 52)
                im[y, x] = step(SILL, s)
            elif y >= RAIL:
                im[y, x] = step(SILL, (4.6, 2.1, 1.8, .6)[y - RAIL])
    for y in range(SILL_Y):
        for x, s in ((0, 2.2), (1, 1.6), (2, 4.4)):
            im[y, x] = step(SILL, s if y < RAIL + 2 else s - .6)


# The bright lines: (how far down the patch 0-1, how far it sways in rows, its length in px, its phase, which way it
# runs as the loop goes, how bright). Each sways once a loop, so they draw together and part like light under water.
RIPPLES = ((.10, 1.0, 21, .10, 1, 1.0), (.30, 1.5, 26, .55, -1, .8), (.48, 1.7, 23, .05, 1, 1.0), (.68, 1.6, 29, .40, -1, .9), (.90, 1.5, 25, .85, 1, .8))


def amber_patch(im, plan, p):
    """The light through the jar on the sill, thrown forward and to the right: hottest where the round jar gathers
    it, deep amber towards its sides, with slow bright lines swaying in it as the coffee and the ice move."""
    y0 = plan.foot - 3
    turn = p / POSES
    for y in range(y0, 64):
        t = (y - y0) / 12
        c = plan.cx + 4 + 25 * t
        half = plan.r * (.98 + .30 * math.sin(math.pi * min(1, .08 + .85 * t)))
        for x in range(64):
            w = (x - c) / half
            w += .05 * math.sin(6 * t + (2 if w > 0 else 0)) * (1 if w > 0 else -1)      # glass bends its edge
            far = abs(w)
            if far > 1.16:
                continue
            if far > .9:                                  # its soft edge: honey melting into the white paint
                im[y, x] = mixc(im[y, x], PATCH[5 if far < .98 else 6], .95 if far < .98 else .75 if far < 1.06 else .38)
                continue
            s = 1.7 + 2.5 * bump(w, -.04, .36) + 1.9 * bump(w, -.02, .3) * bump(t, .3, .3) + 1.9 * max(0, far - .66) / .24 + .8 * t * t
            for at, sway, length, phase, way, bright in RIPPLES:
                row = y0 + 12 * at + .06 * (x - c) + sway * math.sin(2 * math.pi * ((x - c) / length + phase + way * turn))
                row += .5 * math.sin(2 * math.pi * ((x - c) / 11 + phase * 3 - way * turn))
                thick = .55 + .25 * math.sin(2 * math.pi * ((x - c) / 17 + phase * 2))
                s += 2.4 * bright * bump(y, row, thick + .15) * (1 - .5 * w * w)
            im[y, x] = step(PATCH, s)


def shade(im, x0, y0, half, slope, colour, a, end=63):
    """The shadow a thing leaves on the sill, thrown forward and right from its foot."""
    for y in range(y0, end + 1):
        c = x0 + slope * (y - y0)
        for x in range(64):
            if abs(x - c) <= half:
                im[y, x] = mixc(im[y, x], colour, a)


def cloth(im):
    """A blue and white striped cloth, folded, at the panel's corner."""
    for y in range(55, 64):
        end = 13 + (1 if y > 57 else 0) + (1 if y > 60 else 0)
        for x in range(0, end + 1):
            u = (x + (y - 55) // 3) % 7
            s = 1 if x == end or y == 62 else 0           # the fold's shaded side
            if u in (0, 1, 2) or u == 4:
                c = JUG[(3 if u == 4 else 2) - s]
            else:
                c = step(SILL, 5 - 2 * s)
            im[y, x] = c
        dot(im, end + 1, y, SILL[1])


BEAN = ('.bB.', 'bsBb', 'bbsd', '.dd.')


def beans(im):
    """Two coffee beans on the cloth, each with its seam."""
    pal = {'b': col('#7A3C1C'), 'B': col('#B86E38'), 's': col('#1E0A06'), 'd': col('#4A2010')}
    for x0, y0 in ((3, 57), (9, 59)):
        for j, row in enumerate(BEAN):
            for i, ch in enumerate(row):
                if ch != '.':
                    dot(im, x0 + i, y0 + j, pal[ch])


MINT = ('....lll....',
        '...lLLLd...',
        '.ll.dLLd...',
        'lLLL.dd.ll.',
        'ddLLLdslLLd',
        '..dddsddLd.',
        '.....s.....')


def mint(im):
    """A sprig of mint on the white paint."""
    pal = {'l': col('#4FAE4C'), 'L': col('#8AD864'), 'd': col('#22713E'), 's': col('#2F7F3C')}
    for j, row in enumerate(MINT):
        for i, ch in enumerate(row):
            if ch != '.':
                dot(im, 16 + i, 57 + j, pal[ch])


# ---- ice

def cube(im, x0, y0, size, turn, surf, inside, white=0):
    """One clear cube, turned `turn` degrees: a pale upper face, a blue front, white where an edge faces the sun and
    gold down its far side. Under the coffee's surface (the row surf(x)) it glows amber, or tan when the drink is milky
    (white, 0-1)."""
    h = size / 2
    ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for y in range(int(y0 - size), int(y0 + size) + 1):
        for x in range(int(x0 - size), int(x0 + size) + 1):
            a, b = (x - x0) * ca + (y - y0) * sa, (y - y0) * ca - (x - x0) * sa
            if max(abs(a), abs(b)) > h or abs(a) + abs(b) > 2 * h - .8 or not inside(x, y):
                continue
            edge = max(abs(a), abs(b)) > h - 1
            if y > surf(x):
                deep = y - surf(x)
                s = 9 if edge and b < 0 else 5.6 if edge else 8.2 if a > h * .15 else 7.2
                s -= .45 * max(0, deep - 2)
                im[y, x] = mixc(step(COFFEE, s), step(MILK, s - 1.6), white)
            elif edge:
                im[y, x] = ICE[5] if -b >= h - 1 and a < h * .6 else ICE[4] if -a >= h - 1 else GOLD if a >= h - 1 and b > -h * .5 else ICE[0]
            else:
                im[y, x] = ICE[4] if b < -h * .34 else ICE[1] if a < -h * .1 else ICE[3] if a > h * .36 else ICE[2]


# ---- the jar

# ice in the jar: place (in half-widths from the middle, in rows from the surface), size and turn; and how far each
# goes when the second cube settles: across, down, turn.
def jar_ice(plan):
    z = 10 if plan.art else 8
    return ((-.08, -2.6, z - 1, 30, 0, .8, 6), (-.56, .2, z, -14, -.6, -.9, -6), (.62, -.2, z, 18, 1, -.8, 8),
            (.06, 1.4, z, -8, .6, 2.4, 26))


def settle(p):
    """0 while the ice rests, 1 when the cube has dropped; it floats back slowly."""
    return key(p, (7, 0), (9, 1.15), (11, .85), (12, 1), (15, 1), (22, 0))


def tilt(p):
    """How far the coffee's surface leans, in rows at the jar's side."""
    return {8: 1.3, 9: -1.4, 10: 1.0, 11: -.6}.get(p, 0)


def beads(plan):
    """The drops that stay on the jar: (x in half-widths, row, size)."""
    y0, y1 = plan.surf, plan.foot

    def at(v):
        return round(y0 + (y1 - y0) * v)
    still = [(-.82, at(.40), 1), (-.60, at(.72), 0), (.28, at(.62), 0), (.62, at(.36), 1), (.80, at(.68), 0)]
    if plan.art:
        still += [(-.60, at(.22), 0), (.36, at(.28), 0), (.20, at(.585), 1), (.58, at(.56), 0)]
    return still


def runner(plan):
    """The running bead's column, and the rows it starts at, gathers two others at, and reaches."""
    h = plan.foot - plan.surf
    return plan.cx - round(plan.r * .30), [plan.surf + round(h * f) for f in ((.26, .48, .68, .88) if plan.art else (.22, .46, .70, .88))]


def jar(im, plan, p):
    cx, r, behind = plan.cx, plan.r, im.copy()
    lean = tilt(p)

    def inside(x, y):
        return abs(x - cx) <= plan.half(y) - 1.0

    def surf(x):
        return plan.surf + (1.6 if plan.art else 1.1) * math.sqrt(max(0, 1 - ((x - cx) / r) ** 2)) - .6 + lean * (x - cx) / r
    deep = plan.foot - 2 - plan.surf
    for y in range(plan.rim, plan.foot + 1):
        hw = plan.half(y)
        for x in range(math.ceil(cx - hw), math.floor(cx + hw) + 1):
            e = (x - cx) / max(hw, 1)
            v = (y - plan.surf) / deep
            if y > plan.foot - 2:                         # the thick foot, full of light
                im[y, x] = step(COFFEE, 8.4 - 3.2 * abs(e + .1) + (1 if y < plan.foot else -1.5) + 1.4 * bump(e, .42, .2))
            elif y > surf(x) and inside(x, y):
                thick = math.sqrt(max(0, 1 - e * e))
                s = 7.4 - 7.0 * thick ** 1.9
                s += 7.2 * bump(e, .46, .36) * bump(v, .78, .34)     # the sun, gathered by the round jar
                s += 2.6 * bump(e, -.66, .16) * (.4 + .6 * v)
                s += 2.6 * bump(v, 1.02, .13) + 1.9 * bump(v, 0, .16)
                im[y, x] = step(COFFEE, s)
            else:
                im[y, x] = mixc(behind[y, x], GLASS[3], .42 if e < .3 else .30)
    # the coffee's surface, then the ice in it
    for x in range(cx - r, cx + r + 1):
        y = int(math.floor(surf(x))) + 1
        if inside(x, y):
            im[y, x] = COFFEE[7] if x > cx else COFFEE[8]
    g = settle(p)
    for a, b, z, turn, da, db, dt in jar_ice(plan):
        cube(im, cx + a * r + da * g, plan.surf + b + db * g, z, turn + dt * g, surf, lambda x, y: inside(x, y) and y > plan.rim + 1)
    # the glass: its walls, its rolled rim and shoulder
    for y in range(plan.rim, plan.foot + 1):
        hw = plan.half(y)
        a, b = math.ceil(cx - hw), math.floor(cx + hw)
        if y < plan.rim + plan.lip:                       # an open mouth: the far lip, the gap, the near lip
            row = y - plan.rim
            for x in range(a, b + 1):
                e = (x - cx) / hw
                side = abs(e) > (.80, .86, 0)[row] if row else abs(e) < .84
                if side:
                    s = (2.6, 2.4, 3.4)[row] + (1.2 if e < -.2 else 0) - (1.6 if e > .5 else 0)
                    im[y, x] = step(GLASS, s)
                elif row == 0:
                    im[y, x] = behind[y, x]
            if row == 2:
                for x in (a, b):
                    im[y, x] = GLASS[1 if x == a else 0]
            continue
        above = y <= surf(a) + 1
        im[y, a] = GLASS[1] if above else COFFEE[8]
        im[y, b] = GLASS[0] if above else COFFEE[6]
        if y == plan.foot:
            for x in range(a, b + 1):
                im[y, x] = mixc(im[y, x], COFFEE[4], .45)
    prev = None                                           # close the shoulder's outline where it steps outwards
    for y in range(plan.rim + plan.lip, plan.foot - 5):
        hw = plan.half(y)
        a, b = math.ceil(cx - hw), math.floor(cx + hw)
        if prev and y <= plan.surf + 1:
            for x in range(a, prev[0]):
                im[y, x] = GLASS[2]
            for x in range(prev[1] + 1, b + 1):
                im[y, x] = GLASS[0]
        prev = (a, b)
    # the window's long light down the left side, which swells once a loop
    warm = .5 - .5 * math.cos(2 * math.pi * (p - 2) / POSES)
    top, low = plan.surf + 4, plan.foot - (9 if plan.art else 7)
    for y in range(top, low + 1):
        a = math.ceil(cx - plan.half(y))
        im[y, a + 2] = mixc(CREAM, WHITE, warm)
        if plan.art:
            im[y, a + 3] = mixc(im[y, a + 3], CREAM, .62 + .25 * warm)
    for i in range(5 if plan.art else 3):                 # and its curve over the shoulder
        y = plan.rim + plan.lip + plan.throat + 1 + i
        a = math.ceil(cx - plan.half(y))
        im[y, a + 2] = im[y, a + 3] = WHITE
    for y in range(top + 2, top + (9 if plan.art else 5)):
        b = math.floor(cx + plan.half(y))
        im[y, b - 2] = mixc(COFFEE[9], COFFEE[10], warm)
    water(im, plan, p)


def bead(im, x, y, big=0):
    """A drop standing on the glass: bright where the sun enters it, gold where it leaves. big: 0, 1 or 2."""
    marks = (((0, 0, ICE[3]), (0, 1, COFFEE[7])),
             ((0, 0, WHITE), (1, 0, ICE[2]), (0, 1, ICE[2]), (1, 1, COFFEE[8])),
             ((0, 0, WHITE), (1, 0, ICE[4]), (0, 1, ICE[4]), (1, 1, ICE[2]), (0, 2, ICE[2]), (1, 2, GOLD), (0, 3, COFFEE[8]), (1, 3, COFFEE[8])))
    for dx, dy, c in marks[big]:
        dot(im, x + dx, y + dy, c)


def water(im, plan, p):
    """The beads on the cold glass, and the one that runs."""
    cx, r = plan.cx, plan.r
    for a, y, big in beads(plan):
        bead(im, round(cx + a * r), y, big)
    x, (y0, y1, y2, y3) = runner(plan)
    at = [y0, y0, y0, y0, y0, y0, round(y0 + (y1 - y0) * .6), y1, round((y1 + y2) / 2), y2, y3][min(p, 10)]
    if 6 <= p < 22:                                       # the clear track: the glow shows through it, then mists over
        fade = key(p, (12, 1), (22, 0))
        for y in range(y0, min(at, y3) + 1):
            for dx in (0, 1):
                xx = x + dx + (1 if y >= y1 else 0)
                old = .45 + .55 * min(1, (y - y0 + 1) / (.6 * (y3 - y0)))          # the mist comes back from the top
                im[y, xx] = mixc(im[y, xx], COFFEE[7 if dx else 6], .85 * fade * old)
    for i, y in enumerate((y1, y2)):                      # the two it gathers, back by the end
        if p < (7, 9)[i] or p >= 18 + i:
            bead(im, x + 1, y, 1 - i)
    if p >= 20 or p < 4:
        bead(im, x, y0, 0 if 20 <= p < 22 else 1)
    elif p < 10:
        bead(im, x + (1 if p > 6 else 0), at, 2)
    elif p < 13:
        bead(im, x + 1, plan.foot - 3, 1 if p < 12 else 0)


# ---- the tall glass

# puffs of milk: (born at pose, x across in half-widths, how deep it sinks 0-1, its way round, size)
# The milk sinks in threads that curl: (born at pose, where it starts across, how far it swings, how deep it sinks
# 0-1, which way round its foot curls).
THREADS = ((12, .35, -.55, .62, 1), (12, .45, .15, .92, -1), (13, .10, -.75, .98, -1), (14, .50, .35, .55, 1), (14, -.10, -.50, .34, -1))


def puffs(plan, top, p):
    """The milk's soft rounds at pose p: (x, y, radius, weight), strung along each thread, the oldest at its foot."""
    r, deep, out = plan.gr - 1, plan.gfoot - 3 - top, []
    for born, a, swing, sink, way in THREADS:
        age = p - born
        if age < 0:
            continue
        g = 1 - math.exp(-(age + .8) / 1.9)
        for i in range(8):
            u = i / 7
            if u > g:
                break
            x = a + swing * math.sin(1.7 * u) + .12 * math.sin(7 * u + born)
            y = sink * u
            if u > .7:                                    # the foot curls up on itself
                q = (u - .7) / .3 * 3.6
                x += way * .42 * math.sin(q)
                y -= .22 * (1 - math.cos(q)) * .8
            spread = .95 + .9 * u + .16 * age
            out.append((plan.gx + r * x, top + .8 + deep * y, spread, math.exp(-max(0, age - 1.5) / 3.2)))
    return out


def milk(soft, p, x, y):
    """How much milk is at (x, y) of the glass at pose p: 0 black coffee, 1 milk."""
    if p < 12:
        return 0.0
    here = max([0.0] + [w * math.exp(-(((x - a) ** 2 + (y - b) ** 2) / (s * s)) ** 1.3) for a, b, s, w in soft])
    mixed = .56 * key(p, (12, 0), (19, 1))                # what has already softened into the coffee
    return min(1.0, mixed + (1 - mixed) * .95 * here)


def tall_glass(im, plan, p, dx=0, dy=0):
    """The tall glass, moved by (dx, dy) from its place."""
    gx, r, rim, foot = plan.gx, plan.gr, plan.grim, plan.gfoot
    level = round(key(p, (12, plan.glow), (15, plan.ghigh)))
    behind, soft = im.copy(), puffs(plan, level, p)

    def put(x, y, c):
        dot(im, x + dx, y + dy, c)

    def under(x, y):
        x, y = min(63, max(0, x + dx)), min(63, max(0, y + dy))
        return behind[y, x]
    for y in range(rim, foot + 1):
        for x in range(gx - r, gx + r + 1):
            e = (x - gx) / r
            if y in (rim, foot) and abs(e) == 1:
                continue
            if y >= foot - 1:
                m = milk(soft, p, gx, level + 5)
                put(x, y, mixc(COFFEE[8 if e < .5 else 9], step(MILK, 6), min(1, m * 1.2)) if y < foot else GLASS[1])
            elif abs(e) == 1:
                put(x, y, GLASS[1 if e < 0 else 0] if y < level else GLASS[2] if e < 0 else GLASS[1])
            elif y >= level:
                m = milk(soft, p, x, y)
                v = (y - level) / (foot - 2 - level)
                s = 5.6 * abs(e) ** 2.2 + 4.6 * bump(e, .45, .4) * bump(v, .85, .35) + .8
                body = step(COFFEE, s + (2 if y == level else 0))
                put(x, y, body if m < .06 else step(MILK, .6 + 8 * m - .7 * (abs(e) > .7)))
            else:
                put(x, y, mixc(under(x, y), GLASS[3], .4))
    ice = lambda x, y: abs(x - gx) < r and rim + 1 < y  # noqa: E731
    sub = im.copy()
    for i, (a, b, z, turn) in enumerate(((2.6, -4.4, 7, 24), (-3.0, -1.2, 7, -12), (3.0, 1.0, 7, 14))):
        cube(sub, gx + a + dx, level + b + dy, z, turn, lambda x: level + dy, lambda x, y: ice(x - dx, y - dy) and 0 <= x < 64 and 0 <= y < 64,
             white=key(p, (12, 0), (16, 1)))
    im[:] = sub
    for x in range(gx - r, gx + r + 1):                   # its rim
        if abs(x - gx) < r:
            put(x, rim, GLASS[4] if x < gx else GLASS[2])
        if abs(x - gx) < r - 1:
            put(x, rim + 2, mixc(under(x, rim + 2), GLASS[4], .75 if x < gx else .5))
    for y in range(rim + 3, foot - 3):                    # and the light down its side
        put(gx - r + 1, y, CREAM if y < level else mixc(CREAM, GOLD, .25))


# ---- the jug and the hand

def jug_half(v):
    """The jug's half-width v px above its foot."""
    return 3.4 if v < 1 else 4.5 if v < 2 else 5.0 if v < 5.5 else 4.4 if v < 7 else 3.4 if v < 9 else 3.9


def jug(im, x0, y0, turn):
    """A small blue jug, its middle at (x0, y0), tipped `turn` degrees to the left; milk shows in its mouth."""
    ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    body, grip = {}, set()
    for y in range(int(y0) - 12, int(y0) + 13):
        for x in range(int(x0) - 12, int(x0) + 13):
            a, up = (x - x0) * ca - (y - y0) * sa, -(y - y0) * ca - (x - x0) * sa
            v = up + 5.5
            lip = 2.2 if a < 0 and v > 9.6 else 1.0 if a < 0 and v > 8.6 else 0
            if 0 <= v <= 11 and -jug_half(v) - lip <= a <= jug_half(v):
                body[(x, y)] = (a, v)
            h = math.hypot((a - 4.2) / 3.4, (v - 6.2) / 3.6)
            if .55 < h <= 1.05 and a > 3:
                grip.add((x, y))
    for q in grip:
        if q not in body:
            dot(im, *q, JUG[1])
    for (x, y), (a, v) in body.items():
        c = JUG[3] if a < -2.2 else JUG[2] if a < 2 else JUG[1]
        if v > 10:
            c = CREAM if turn > 8 and a < 2 else JUG[4]
        elif v > 9 and abs(a + .3) < 2.6 and turn <= 8:   # the milk in it, seen over the near lip
            c = CREAM
        elif v > 8 and turn <= 8:
            c = JUG[4] if a < 1.5 else JUG[3]
        elif v < 1:
            c = JUG[1] if a < 1 else JUG[0]
        elif a < -2.2 and 2.4 < v < 5.4 and a > -3.6:
            c = JUG[5]
        dot(im, x, y, c)


def spout(x0, y0, turn):
    """Where the milk leaves the tipped jug."""
    ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    a, up = -5.8, 5.0
    return x0 + a * ca - up * sa, y0 - a * sa - up * ca


def arm(im, hand, elbow, w=3.2):
    """A forearm from the hand up and out of the panel, its coral sleeve rolled to below the elbow."""
    (x0, y0), (x1, y1) = hand, elbow
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    for y in range(64):
        for x in range(64):
            t, s = (x - x0) * ux + (y - y0) * uy, (x - x0) * -uy + (y - y0) * ux
            if t < 0 or t > length:
                continue
            if t < 9:
                half = w - .7 + .07 * t
                if abs(s) <= half:
                    im[y, x] = step(SKIN, 3 if s < -half + 1.8 else 2 if s < half - 1.1 else 1)
            else:
                half = w + (1.0 if t < 12 else .5)         # the roll stands out from the sleeve
                if abs(s) <= half:
                    q = 1 if t < 10 else 3 if t < 11 and s < 1 else 2
                    im[y, x] = step(SLEEVE, 0 if 12 <= t < 13 else q - (1 if s > half - 1.6 else 0))


GRIP = ('...llL..',                                          # a hand round the glass, from the right
        '.lLLLLL.',
        'lLLmmLLm',
        'dddmLLmm',
        'lLLLmLmm',
        'dddmmLmm',
        'lLLLmmmm',
        'dddmmmmd',
        '.lLLmmd.',
        '..dddd..')
FIST = ('..lLLl..',                                          # a hand round the jug's handle
        '.lLLLLm.',
        'lLLmLLmm',
        'dddmLmmm',
        'lLLLmmmd',
        'dddmmmd.',
        '.lLLmd..',
        '..ddd...')


def hand(im, rows, x0, y0):
    pal = {'L': SKIN[3], 'l': SKIN[4], 'm': SKIN[2], 'd': SKIN[1]}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                dot(im, x0 + i, y0 + j, pal[ch])


# ---- who is where: poses

def glass_at(p):
    """The glass's offset from its place and whether the hand holds it; None while it is away."""
    moves = {1: (9, -7, True), 2: (2, -3, True), 3: (0, 0, True), 20: (0, 0, True), 21: (2, -3, True), 22: (10, -7, True)}
    if p in (0, 23):
        return None
    return moves.get(p, (0, 0, False))


def jug_at(plan, p):
    """The jug's middle, its tip in degrees, and whether the hand holds it."""
    (x0, y0), (x1, y1) = plan.jug, plan.pour
    go = {9: 0, 10: .45, 11: 1, 12: 1, 13: 1, 14: 1, 15: 1, 16: .4, 17: 0}
    tip = {10: 4, 11: 30, 12: 58, 13: 64, 14: 58, 15: 24, 16: 4}
    g = go.get(p, 0)
    return x0 + (x1 - x0) * g, y0 + (y1 - y0) * g, tip.get(p, 0), p in go


def frame(p, art):
    """Pose p of one version: a 64 x 64 x 3 picture."""
    plan = PLANS[art]
    im = outside(art)
    sill(im, plan)
    at = glass_at(p)
    jx, jy, turn, held = jug_at(plan, p)
    amber_patch(im, plan, p)
    if at and at[1] > -2:
        shade(im, plan.gx + 2, plan.gfoot - 1, plan.gr - .5, 2.2, COFFEE[4], .42)
    if not held or p in (9, 17):
        shade(im, plan.jug[0] + 2, plan.jug[1] + 4, 4.5, 2.2, SILL[0], .75)
    cloth(im)
    mint(im)
    beans(im)
    jar(im, plan, p)

    def grip_glass():
        hx, hy = plan.gx + plan.gr - 4 + at[0], plan.grim + 6 + at[1]
        arm(im, (hx + 6, hy + 3), (hx + 19, hy - 24))
        hand(im, GRIP, hx, hy)
    if at and at[2]:
        tall_glass(im, plan, p, at[0], at[1])
        grip_glass()
        jug(im, jx, jy, turn)
    else:
        if at:
            tall_glass(im, plan, p)
        if 12 <= p <= 14:
            sx, sy = spout(jx, jy, turn)
            level = round(key(p, (12, plan.glow), (15, plan.ghigh)))
            for y in range(round(sy), level + 1):
                dot(im, sx - .5, y, CREAM)
                if y < level - 2:
                    dot(im, sx + .5, y, MILK[7])
        if held:                                          # it holds the handle from above
            ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
            hx, hy = min(61, jx + 6.8 * ca - .6 * sa), jy - 6.8 * sa - 2 * ca
            arm(im, (hx + .5, hy - 1), (hx + 7, hy - 30))
        jug(im, jx, jy, turn)
        if held:
            hand(im, FIST, round(hx) - 3, round(hy) - 4)
    return np.clip(np.round(im), 0, 255)


def as_dict(im):
    return {(x, y): hexc(im[y, x]) for y in range(64) for x in range(64)}


def paint(v):
    """The still pixels are the backdrop; every pixel that changes is in the one moving layer."""
    poses = [as_dict(frame(p, v.art)) for p in range(POSES)]
    moving = {q for q in poses[0] if any(f[q] != poses[0][q] for f in poses)}
    if not v.art:
        assert not [q for q in moving if 10 <= q[0] <= 54 and q[1] < 28], 'something moves by the clock'
    for q, c in poses[0].items():
        if q not in moving:
            v.back.put(*q, C(c))
    v.anim('life', [{q: poses[k // 2][q] for q in moving} for k in range(N)], lit=False)


if __name__ == '__main__':
    _, problems, code = ck.build(SLUG, paint, META, n=N, speed_ms=200, text=TEXT,
                                 background={"gradient": ['#A8DCF6', '#F0F8DC']})
    if problems or code:
        sys.exit(f'PROBLEMS: {problems} check exit {code}')
