"""rooftop-dj: Rooftop DJ, the eighth of Music III: Summer Festival. A flat rooftop high above an invented city at
golden hour: a big soft sun sinks between glass towers that catch it in gold strips, under a sky that runs from
violet at the top through rose to tangerine at the horizon. In front of the sun stands a simple DJ table of our
own, two turntables and a mixer on it, cables hanging from its edge and a laptop's soft glow on the DJ's chin;
the DJ, in headphones, has one hand on the mixer and one raised against the sun. Round the booth: a string of
festoon bulbs on plain poles, two potted palms (on the art version), a low glass railing at the roof's edge,
and a small crowd of dancers in cool silhouette, lit only on their edges. A pigeon sits on the railing and bobs its head on the beat.

The story, once a loop: frame 0 is the peak of the build, the DJ's hand up, the crowd's hands up and the sun
touching the towers. Then the drop: the DJ's hand comes down, the crowd jumps once together, and the pigeon takes
off, circles once and lands on the railing again. The sun sinks a step and the towers' gold strips slide down a
row; a few windows light up. The groove rolls on, eases into a quiet breakdown with the hands low and the booth's
wash lights cool, then builds again: the DJ nods and turns a knob, the crowd sways and its hands rise, the wash
lights swell from cool to warm, the windows go out, the sun and its strips ease back up, and the DJ's hand goes up
to where the loop began.

How it keeps calm: everything moves on the shared beat of three frames (two that may change, one that holds),
the light included. The wash lights change colour and strength in slow swells, the bulbs are steady, and the sun
and the strips move in half steps. On the face nothing at x 10-54 above row 28 changes: the sky behind the clock
is still, the sun's disc sits low between the towers and the tall towers stand at the sides. The art version
raises the sun high and huge between the towers, draws the DJ larger and hangs the bulbs zigzagging overhead."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, stops_colour  # noqa: E402

SLUG = 'rooftop-dj'
FRAMES = 48
SPEED = 200
STEPS = 32                          # the beat's distinct moments in a loop
META = {"title": "Rooftop DJ", "category": "creative",
        "description": "A DJ on a rooftop at sunset raises a hand against a huge low sun between glass towers, "
                       "a small crowd dancing in silhouette. #house #rooftop #pixelart"}

# Golden hour, top to bottom as (row, colour): violet behind the clock, then rose and tangerine to a gold horizon.
SKY = [(0, '#1C1748'), (9, '#271B58'), (18, '#3A2068'), (25, '#552874'), (29, '#8A3A7C'), (33, '#C4507A'),
       (37, '#EE7260'), (41, '#FF9850'), (45, '#FFBC62')]
ART_SKY = [(0, '#2A1A5A'), (7, '#422270'), (14, '#6E2E7C'), (20, '#A8447C'), (26, '#DC5E6C'), (32, '#FA8456'),
           (39, '#FFA652'), (45, '#FFC466')]

# The story, on the 32 moments of a loop.
DROP = 2                            # the hand comes down, the crowd jumps, the pigeon takes off
FLIGHT = (3, 15)                    # the pigeon's circle, take-off to landing
RAISE = 28                          # the DJ's hand goes up again


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def swell(t, a, b, c, d):
    return sk.ease((t - a) / max(1, b - a)) - sk.ease((t - c) / max(1, d - c))


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


# ---- shapes, as masks of the pixels whose centres they cover

def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


def seg(x0, y0, x1, y1, w):
    """A thick line from (x0, y0) to (x1, y1), w wide."""
    vx, vy = x1 - x0, y1 - y0
    u = np.clip(((CX - x0) * vx + (CY - y0) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
    return np.hypot(CX - x0 - u * vx, CY - y0 - u * vy) <= w / 2


def poly(points):
    """A filled polygon (even-odd rule)."""
    inside = np.zeros((N, N), bool)
    for (xa, ya), (xb, yb) in zip(points, points[1:] + points[:1]):
        cross = ((ya > CY) != (yb > CY))
        xs = xa + (CY - ya) * (xb - xa) / np.where(yb == ya, 1e-6, yb - ya)
        inside ^= cross & (CX < xs)
    return inside


def box(x0, y0, x1, y1):
    """Pixels x0..x1, y0..y1, ends included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def edges(m):
    """The pixels of a mask with a 4-neighbour outside it."""
    p = np.pad(m, 1)
    inner = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    return m & ~inner


def tops(m):
    up = np.zeros_like(m)
    up[1:] = m[:-1]
    return m & ~up


def over(im, mask, c, a=1.0):
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + c * m


def screen(im, c, a):
    a = np.clip(a, 0, 1)[..., None] if isinstance(a, np.ndarray) else a
    return 1 - (1 - im) * (1 - c * a)


# ---- where things are on each version

LAY = {
    False: dict(sky=SKY, sun=(32.0, 45.0, 15.0), horizon=45, rail=44, far=49, tt=50, w=13, front=7, s=1.25,
                hand=(-6.2, -12.4, -8.4, -15.0),
                towers=[(0, 8, -1, 'L'), (9, 19, 31, 'l'), (45, 54, 30, 'r'), (55, 63, -1, 'R')],
                perch=(57, 44), radius=5.5, way=-1, lift=1.0, shift=-4.0),
    True: dict(sky=ART_SKY, sun=(32.0, 24.5, 14.5), horizon=45, rail=44, far=49, tt=50, w=15, front=7, s=1.45,
               hand=(-6.0, -12.8, -7.6, -16.6),
               towers=[(0, 12, 5, 'L'), (13, 17, 27, 'l'), (47, 50, 24, 'r'), (51, 63, 2, 'R')],
               perch=(45, 44), radius=7.0, way=1, lift=2.5, shift=6.0),
}


# ---- light: the wash lights, cool in the breakdown and warm at the peak

COOL = col('#4CB8FF')
COOL2 = col('#8A6CFF')
WARM = col('#FF5CA0')
WARM2 = col('#FFB04C')


def warmth(t):
    """0 cool .. 1 warm: warm through the drop and groove, cooling into the breakdown, swelling back in the build."""
    if t <= 6:
        return 1.0
    if t <= 13:
        return 1 - .85 * sk.ease((t - 6) / 7)
    if t <= 18:
        return .15
    return .15 + .85 * sk.ease((t - 18) / 12)


def level(t):
    """The wash's strength: full at the drop, low in the breakdown, a gentle pulse every two beats in the groove."""
    base = .55 + .45 * warmth(t)
    pulse = .12 * (1 if (t // 2) % 2 == 0 else 0) * (1 if t < 12 or t > 22 else 0)
    return base + pulse


def wash_colour(t, i):
    w = warmth(t)
    a = COOL if i % 2 == 0 else COOL2
    b = WARM if i % 2 == 0 else WARM2
    return a * (1 - w) + b * w


def sink(t):
    """How far the sun has sunk, 0..1: a step at the drop, back in the breakdown and build."""
    return sk.ease((t - DROP) / 2) - sk.ease((t - 19) / 6)


def hands(t):
    """The crowd's hands, 0 low .. 1 high."""
    if t <= 6:
        return 1.0
    if t <= 15:
        return 1 - .9 * sk.ease((t - 6) / 9)
    if t <= 19:
        return .1
    return .1 + .9 * sk.ease((t - 19) / 11)


def jump(t):
    """The crowd's lift at the drop, in pixels."""
    return {3: 2, 4: 2}.get(t, 0)


# ---- the sky, the sun and the city

def sky(art):
    stops = LAY[art]['sky']
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    return im


SUN_CORE, SUN_MID, SUN_EDGE = col('#FFF6D2'), col('#FFDC78'), col('#FFA448')


def sun(im, t, art, disc_only=False):
    x0, y0, r = LAY[art]['sun']
    y = y0 + sink(t)
    d = np.hypot(CX - x0, CY - y)
    if not disc_only:                                         # the halo stays where it is
        dh = np.hypot(CX - x0, CY - y0)
        halo = np.clip(1 - (dh - r) / (1.9 * r), 0, 1) ** 2 * .55
        if not art:                                          # kept off the sky behind the date
            halo = halo * np.clip((CY - 24) / 7, 0, 1)
        im = screen(im, col('#FFB868'), halo)
    a = np.clip(r - d + .5, 0, 1)
    u = np.clip(d / r, 0, 1)
    c = np.where((u < .55)[..., None], SUN_CORE * (1 - u / .55)[..., None] + SUN_MID * (u / .55)[..., None],
                 SUN_MID * (1 - (u - .55) / .45)[..., None] + SUN_EDGE * ((u - .55) / .45)[..., None])
    # a little warmer on the lower limb, as the haze thickens near the horizon
    low = np.clip((CY - y) / r, 0, 1)[..., None] * .35
    c = c * (1 - low) + col('#FF9A50') * low
    return im * (1 - a[..., None]) + c * a[..., None]


@functools.lru_cache(maxsize=None)
def far_city():
    """A far, hazy line of low blocks behind the railing: [(x0, x1, top)]."""
    rng = np.random.RandomState(5)
    out, x = [], 0
    while x < N:
        w = 3 + int(rng.randint(5))
        out.append((x, x + w - 1, 37 + int(rng.randint(6))))
        x += w
    return out


def city(im, t, art):
    L = LAY[art]
    hz = L['horizon']
    for x0, x1, top in far_city():
        if not art and top < 38:
            top = 38
        for y in range(top, hz + 1):
            v = (y - top) / max(1, hz - top)
            base = col(stops_colour(L['sky'], y)) * .45 + col('#6A3466') * .55
            im[y, x0:x1 + 1] = base * (1 - .25 * v)
        im[top, x0:x1 + 1] = im[top, x0:x1 + 1] * .75 + col('#FFB07A') * .25
    # a few warm windows, steady
    rng = np.random.RandomState(9)
    for _ in range(14):
        x = int(rng.randint(N))
        y = int(40 + rng.randint(5))
        if np.all(im[y, x] < .8):
            im[y, x] = im[y, x] * .4 + col('#FFD490') * .6
    return im


GLASS_TOP, GLASS_LOW = col('#1E2050'), col('#36285A')
STRIP = col('#FFB850')


def strips(t):
    """The gold strips' offset, in rows: down a row at the drop, back up in the breakdown."""
    return sink(t)


# windows that light after the drop and go out in the build: (tower, column from the tower's left, row, lights at)
WINDOWS = {False: [(1, 2, 37, 5), (1, 6, 33, 7), (2, 3, 35, 6), (2, 7, 39, 8), (0, 3, 24, 9), (3, 5, 20, 10)],
           True: [(0, 4, 20, 5), (0, 8, 33, 7), (3, 5, 14, 6), (3, 9, 30, 8), (1, 2, 34, 9), (2, 1, 30, 10)]}


def tower(im, x0, x1, top, kind, t, art):
    """A glass tower: mullions every three columns, a faint floor line every four rows, gold strips of the sun's
    reflection on the side towards it, and a lit corner."""
    L = LAY[art]
    sx = L['sun'][0]
    hz = L['horizon']
    off = strips(t)
    toward = 1 if x0 < sx else -1                             # which way the sun is
    # the crown: tall towers get a slanted or stepped top of their own
    for x in range(x0, x1 + 1):
        u = (x - x0) / max(1, x1 - x0)
        if kind == 'L':
            ttop = top + round(6 * (1 - u)) if art else top
        elif kind == 'R':
            ttop = top + (3 if (x - x0) < 4 and art else 0)
        else:
            ttop = top
        far = abs(x - (x1 if toward > 0 else x0))            # columns from the sun-facing side
        near = 1 - far / max(1, x1 - x0)                       # 1 at the sun-facing side
        for y in range(max(0, ttop), hz + 1):
            v = y / hz
            c = GLASS_TOP * (1 - v) + GLASS_LOW * v
            # the sky's own colour in the glass, and the far side in shade
            c = c * .68 + col(stops_colour(L['sky'], min(hz, y + 6))) * .32
            c = c * (.78 + .22 * near)
            if (x - x0) % 3 == 2 and x not in (x0, x1):
                c = c * .86
            # a soft sheen of the sun down the side towards it
            c = c * (1 - .3 * near ** 3) + col('#FF9C70') * .3 * near ** 3
            # the strips: one every six rows, each its own length and strength, blended between rows as they slide
            g = 0.0
            for j in range(int((y - 1 - off) // 6) - 1, int((y - 1 - off) // 6) + 2):
                d = abs(y - (6 * j + 1 + off))
                if d >= 1:
                    continue
                h = (j * 7 + x0 * 13) % 11 / 10                # 0..1, this strip's own
                reach = (.25 + .55 * h) * (x1 - x0 + 1)
                if far < reach:
                    g = max(g, (1 - d) * (.6 + .35 * h) * (1 - far / reach) ** .6 * (.6 + .4 * v))
            c = c * (1 - g) + STRIP * g
            im[y, x] = c
        if 0 <= ttop < N:
            im[max(0, ttop), x] = im[max(0, ttop), x] * .5 + col('#FFD8A0') * .5
    # the sun-facing corner, lit
    cx = x1 if toward > 0 else x0
    for y in range(max(0, top), hz + 1):
        im[y, cx] = im[y, cx] * .7 + col('#FFC88A') * .3 * (.4 + .6 * y / hz)
    return im


def windows(im, t, art):
    towers = LAY[art]['towers']
    for ti, dx, y, at in WINDOWS[art]:
        x0, x1, top, kind = towers[ti]
        x = x0 + dx
        if not (x0 < x < x1) or y <= max(0, top):
            continue
        on = swell(t, at, at + 4, 20 + (at - 5), 25 + (at - 5))
        # dark glass to warm amber through a dark rose step
        c0 = im[y, x].copy()
        mid = col('#8A3A5A')
        c = c0 * (1 - 2 * on) + mid * 2 * on if on < .5 else mid * (2 - 2 * on) + col('#E8A464') * (2 * on - 1)
        for xx in (x, x + 1):
            if x0 < xx < x1:
                im[y, xx] = c
    return im


# ---- the roof: deck, railing, poles and bulbs, palms

def deck(im, art):
    L = LAY[art]
    for y in range(L['far'], N):
        v = (y - L['far']) / (N - L['far'])
        im[y, :] = col('#B06A5A') * (1 - v) + col('#3A2234') * v
        if (y - L['far']) in (1, 4, 8, 13):                  # the joints of the deck boards, wider as they near
            im[y, :] = im[y, :] * .86
    # the sun's path on the deck, behind the booth
    x0 = LAY[art]['sun'][0]
    for y in range(L['far'], N):
        w = 3 + (y - L['far']) * .9
        a = np.clip(1 - np.abs(CX[y] - x0) / w, 0, 1) * .35 * (1 - (y - L['far']) / (N - L['far']))
        im[y] = im[y] * (1 - a[:, None]) + col('#FFC478') * a[:, None]
    return im


def railing(im, art):
    """A low glass railing at the roof's edge: a pale top rail, tinted glass and a seam every so often."""
    L = LAY[art]
    r0, r1 = L['rail'], L['far'] - 1
    glass = col('#BCD8F0')
    for y in range(r0 + 1, r1 + 1):
        im[y] = im[y] * .8 + glass * .2
    im[r0] = im[r0] * .3 + col('#FFE0B0') * .7
    im[r1] = im[r1] * .75 + col('#2A1A34') * .25
    for x in range(3, N, 12):
        for y in range(r0 + 1, r1 + 1):
            im[y, x] = im[y, x] * .7 + col('#E8F2FF') * .3
    return im


BULB_ON = col('#FFF0B8')


def bulb_strings(art):
    """[(points of the wire, bulb places)]: plain wires from pole top to pole top."""
    if art:
        spans = [((1, 3), (62, 7), 3.0), ((62, 11), (1, 15), 3.0)]
    else:
        spans = [((1, 25), (15, 35), 1.5), ((62, 25), (49, 35), 1.5)]
    out = []
    for (xa, ya), (xb, yb), sag in spans:
        n = abs(xb - xa)
        pts = []
        for i in range(n * 3 + 1):
            u = i / (n * 3)
            pts.append((xa + (xb - xa) * u, ya + (yb - ya) * u + sag * 4 * u * (1 - u)))
        bulbs = [pts[j] for j in range(6, len(pts) - 3, 12)]
        out.append((pts, bulbs))
    return out


def poles(art):
    """Plain upright poles, each ending at its top anchor: [(x, top, bottom)]."""
    if art:
        return [(1, 3, 58), (62, 7, 58)]
    return [(1, 25, 58), (62, 25, 58), (15, 35, 49), (49, 35, 49)]


def festoon(im, art):
    for x, top, bottom in poles(art):
        for y in range(top, bottom + 1):
            im[y, x] = col('#2A1C30')
            if x + 1 < N and y > top:
                im[y, x] = col('#3A2838') if y % 2 else col('#2A1C30')
    for pts, bulbs in bulb_strings(art):
        seen = set()
        for x, y in pts:
            p = (int(math.floor(x + .5)), int(math.floor(y + .5)))
            if p not in seen and 0 <= p[0] < N and 0 <= p[1] < N:
                seen.add(p)
                im[p[1], p[0]] = im[p[1], p[0]] * .35 + col('#2A1828') * .65
        for x, y in bulbs:
            bx, by = int(math.floor(x)), int(math.floor(y + 1.5))
            glow = np.clip(1 - np.hypot(CX - bx - 1, CY - by - 1) / 3.2, 0, 1) ** 2 * .45
            im = screen(im, col('#FFC070'), glow)
            for dx, dy, c in ((0, 0, BULB_ON), (1, 0, col('#FFE08A')), (0, 1, col('#FFD070')), (1, 1, col('#F0A050'))):
                if 0 <= bx + dx < N and 0 <= by + dy < N:
                    im[by + dy, bx + dx] = c
    return im


def palm(im, x, base, art, mirror=False):
    """A potted palm: a terracotta pot, a short curved trunk and drooping fronds, backlit."""
    s = 1.0
    w = -1 if mirror else 1
    pot = poly([(x - 3, base - 5), (x + 3, base - 5), (x + 2, base), (x - 2, base)])
    rimm = box(x - 3, base - 6, x + 2, base - 5) if not mirror else box(x - 2, base - 6, x + 3, base - 5)
    trunk = seg(x, base - 6, x + w * 1, base - 14 * s, 1.6)
    top = (x + w * 1.2, base - 14.5 * s)
    fronds = np.zeros((N, N), bool)
    for ang, ln, droop in ((-150, 7, 3), (-110, 6, 2), (-65, 6, 2), (-25, 7, 3), (165, 5, 3), (15, 5, 3)):
        a = math.radians(ang)
        pts = []
        for i in range(8):
            u = i / 7
            px = top[0] + w * math.cos(a) * ln * u
            py = top[1] + math.sin(a) * ln * u + droop * u * u
            pts.append((px, py))
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            fronds |= seg(xa, ya, xb, yb, 1.7 - 0.6 * ((xa - top[0]) ** 2 + (ya - top[1]) ** 2) ** .5 / ln)
    im = over(im, pot, col('#8A4030'))
    im = over(im, rimm, col('#B4583A'))
    im = over(im, trunk, col('#4A2A24'))
    im = over(im, fronds, col('#1E3A2C'))
    lit = edges(fronds) & tops(fronds | trunk)
    im = over(im, lit, col('#C8A050'), .55)
    im = over(im, edges(pot) & (CX > x if not mirror else CX < x + 1) & tops(pot | ~pot), col('#E89058'), .5)
    return im


# ---- the booth

def booth(im, t, k, art):
    """The table: a front panel washed by three small lights on the deck, turntables, a mixer and a laptop on top,
    cables hanging over the front edge."""
    L = LAY[art]
    c, w, tt, fr = 32, L['w'], L['tt'], L['front']
    x0, x1, y1 = c - w, c + w, tt + fr
    # the front panel, dark
    panel = box(x0, tt + 1, x1, y1)
    im = over(im, panel, col('#1E1626'))
    # the wash: three small cans on the deck, throwing colour up the panel and onto the deck
    lv = level(t)
    for i, lx in enumerate((c - w + 5, c, c + w - 5)):
        wc = wash_colour(t, i)
        d = np.hypot((CX - lx - .5) / 1.6, (CY - y1 - 1.5))
        cone = np.clip(1 - d / (fr + 1.5), 0, 1) ** 1.3 * .75 * lv
        im = screen(im, wc, cone * panel)
        pool = np.clip(1 - np.hypot((CX - lx - .5) / 2.2, CY - y1 - 2) / 4.5, 0, 1) ** 2 * .45 * lv
        im = screen(im, wc, pool * (CY > y1 + 1))
        im[y1 + 1:y1 + 3, lx - 1:lx + 2] = col('#141018')
        im[y1 + 1, lx - 1:lx + 2] = wc * .55 + .45
        im[y1 + 1, lx] = wc * .25 + .75
    # the panel's edges and a plain trim line
    im[tt + 1, x0:x1 + 1] = col('#3A2E40')
    im[tt + 1:y1 + 1, x0] = im[tt + 1:y1 + 1, x0] * .6 + col('#4A3A50') * .4
    im[tt + 1:y1 + 1, x1] = im[tt + 1:y1 + 1, x1] * .6 + col('#4A3A50') * .4
    im[y1, x0:x1 + 1] = im[y1, x0:x1 + 1] * .7
    # the table top: a thin lit edge
    im[tt, x0 - 1:x1 + 2] = col('#2A2030')
    im[tt - 1, x0 - 1:x1 + 2] = col('#7A5E6A')
    # cables: off the table's ends, down to the deck, where they curl
    for side in (-1, 1):
        cx = (x0 - 1) if side < 0 else (x1 + 1)
        for y in range(tt, y1 + 2):
            xx = cx + side * (1 if y > tt + 2 and y < y1 - 1 else 0)
            im[y, xx] = col('#0E0A14') * .8 + im[y, xx] * .2
        for dx in (1, 2, 3):
            im[y1 + 2, cx + side * dx] = col('#0E0A14') * .6 + im[y1 + 2, cx + side * dx] * .4
    return im


def gear(im, t, k, art, knob):
    """The table top, seen a little from above: two turntables with their records and tonearms, a mixer between,
    and a laptop on a stand (all drawn over the DJ's lower body)."""
    L = LAY[art]
    c, w, tt = 32, L['w'], L['tt']
    pw = 5 if art else 4                                     # a platter's half width
    # the laptop: the back of its lid, plain, raised on a stand right of the mixer
    lx0 = c + 3
    im = over(im, box(lx0, tt - 7, lx0 + 3, tt - 4), col('#4A4658'))
    im[tt - 7, lx0:lx0 + 4] = col('#A8A2B8')
    im[tt - 3, lx0 + 1:lx0 + 3] = col('#2A2432')
    # the table top
    top = box(c - w - 1, tt - 3, c + w + 1, tt - 1)
    im = over(im, top, col('#3A3040'))
    im[tt - 3, c - w - 1:c + w + 2] = col('#6A5462')
    for side in (-1, 1):
        cx = c + side * (w - pw - 2)
        im = over(im, box(cx - pw - 1, tt - 3, cx + pw + 1, tt - 1), col('#2A2432'))
        im[tt - 3, cx - pw - 1:cx + pw + 2] = col('#5E5260')
        # the record: a flat dark ellipse, its far rim catching the sky, a warm label in the middle
        rec = np.hypot((CX - cx - .5) / (pw + .2), (CY - tt + 1.5) / 1.25) <= 1.0
        im = over(im, rec, col('#0E0A12'))
        im = over(im, rec & tops(rec), col('#9A8494'), .8)
        im[tt - 2, cx] = col('#E0904C')
        # the tonearm: a short slant from its post at the back right onto the record's edge
        pv = cx + pw + 1
        im[tt - 4, pv] = col('#B8ACB8')
        im[tt - 3, pv - 1] = col('#D8CCD4')
        im[tt - 2, pv - 2] = col('#D8CCD4')
    # the mixer: a small slab with steady coloured dots and one knob the hand turns
    mx0, mx1 = c - 2, c + 2
    im[tt - 3:tt, mx0:mx1 + 1] = col('#4A4252')
    im[tt - 3, mx0:mx1 + 1] = col('#7A7084')
    im[tt - 2, mx0] = col('#5CE0C8')
    im[tt - 2, mx1] = col('#FF8AB8')
    im[tt - 2, c - 1 + (1 if knob else 0)] = col('#FFF0D8')
    return im


def laptop_light(art):
    L = LAY[art]
    lx, ly = 32 + 4.5, L['tt'] - 7
    return np.clip(1 - np.hypot(CX - lx, (CY - ly) * 1.2) / (8 * L['s']), 0, 1) ** 1.2


# ---- the DJ: in headphones behind the table, a silhouette against the sun with a lit edge

SKIN = col('#5A3228')
SHIRT = col('#1A2A48')
HAIR = col('#140C14')
PHONES = col('#262030')


def dj_pose(t):
    """('up' | 'down' | 'knob', head nod in px)."""
    if t >= RAISE or t < DROP:
        return 'up', 0
    if t in (DROP, DROP + 1):
        return 'down', 1                                    # the hand comes down on the drop
    nod = 1 if t % 2 == 0 and not (13 <= t <= 18) else 0
    if 19 <= t < RAISE:
        return 'knob', nod
    return 'down', nod


def dj(im, t, art):
    L = LAY[art]
    s, tt = L['s'], L['tt']
    pose, nod = dj_pose(t)
    ox, oy = 32.0, float(tt)

    def P(u, v):
        return ox + u * s, oy + v * s

    # the body
    torso = poly([P(-3.9, -9.4), P(-3.0, -10.6), P(3.0, -10.6), P(3.9, -9.4), P(3.3, 0), P(-3.3, 0)])
    neck = seg(*P(0, -10.4), *P(0, -11.8), 2.0 * s)
    hx_, hy_ = P(0, -13.8 + nod)
    head = disc(hx_, hy_, 2.55 * s, 0.92)
    hair = disc(hx_, hy_ - .8 * s, 2.5 * s, 1.05) & (CY < hy_ - .4 * s)
    ring = np.abs(np.hypot(CX - hx_, (CY - hy_ + .3 * s) * .95) - 2.95 * s)
    band = (ring <= .55 * max(1, s * .8)) & (CY < hy_ - .2 * s)
    cups = disc(hx_ - 2.9 * s, hy_ + .3 * s, 1.2 * s, .8) | disc(hx_ + 2.9 * s, hy_ + .3 * s, 1.2 * s, .8)
    arms = np.zeros((N, N), bool)                            # sleeves to the elbow
    fore = np.zeros((N, N), bool)                            # bare forearms
    handm = np.zeros((N, N), bool)
    # the right hand (ours): on the mixer, turning a knob in the build
    kx = 1.6 if pose == 'knob' and t % 2 else .6
    arms |= seg(*P(3.4, -9.4), *P(4.9, -6.4), 2.3 * s)
    fore |= seg(*P(4.9, -6.4), *P(5.4, -5.2), 1.9 * s) | seg(*P(5.4, -5.2), *P(kx + 1.0, -1.8), 1.8 * s)
    handm |= disc(*P(kx + .6, -1.4), 1.1 * s)
    # the other hand: raised high, or down on the left deck
    if pose == 'up':
        ex_, ey_, hx3, hy3 = L['hand']
        sh, el, hd = P(-3.5, -9.6), P(ex_, ey_), P(hx3, hy3)
        mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)
        arms |= seg(*sh, *mid, 2.3 * s)
        fore |= seg(*mid, *el, 2.0 * s) | seg(*el, *hd, 1.8 * s)
        handm |= disc(hd[0], hd[1] - .6 * s, 1.25 * s, .85)
        handm |= seg(hd[0] - .3 * s, hd[1] - 1.2 * s, hd[0] - .6 * s, hd[1] - 2.3 * s, .9 * s)   # fingers, open
        handm |= seg(hd[0] + .5 * s, hd[1] - 1.2 * s, hd[0] + .8 * s, hd[1] - 2.2 * s, .9 * s)
    else:
        el, hd = P(-5.8, -5.0), P(-6.8, -1.6)
        arms |= seg(*P(-3.4, -9.4), *P(-4.9, -6.6), 2.3 * s)
        fore |= seg(*P(-4.9, -6.6), *el, 1.9 * s) | seg(*el, *hd, 1.8 * s)
        handm |= disc(hd[0], hd[1], 1.1 * s)
    body = torso | neck | arms | fore
    whole = body | head | hair | band | cups | handm
    im = over(im, torso | arms, SHIRT)
    # a little volume: the chest catches the laptop's light, the sides fall into shade
    chest = torso & (np.abs(CX - ox) < 1.6 * s) & (CY > oy - 9 * s)
    im = over(im, chest, col('#2A3E64'), .5)
    im = over(im, neck | handm | head | fore, SKIN)
    im = over(im, hair, HAIR)
    im = over(im, cups, PHONES)
    im = over(im, band, col('#3A3248'))
    # the laptop's soft cool light on the chin, the chest and the mixer hand
    ll = laptop_light(art) * (CY > hy_ + .6 * s)
    im = screen(im, col('#9CC8FF'), ll * .35 * (head | handm | neck | fore))
    # the sun's edge all round the outline, gold where the sun is behind and rose elsewhere
    rim = edges(whole) & (CY < oy - .5)
    sunx, suny, r = L['sun']
    near = np.clip(1 - (np.hypot(CX - sunx, CY - suny - sink(t)) - r) / 6, 0, 1)
    rimc = col('#FF9A60')[None, None] * (1 - near[..., None]) + col('#FFE2A0')[None, None] * near[..., None]
    m = (rim * .7)[..., None]
    im = im * (1 - m) + rimc * m
    # a lit headband and cups
    im = over(im, tops(band), col('#FFE0B0'), .8)
    im = over(im, cups & ~np.roll(cups, 1, axis=1) & (CX < hx_), col('#E86AA0'), .6)
    im = over(im, cups & ~np.roll(cups, -1, axis=1) & (CX > hx_), col('#E86AA0'), .6)
    return im


# ---- the crowd: a few dancers in cool silhouette, lit only on their edges

# x of the feet, row of the feet, height, shade, which way the sun is from them (-1 left, 1 right), style
DANCERS = {
    False: [(8.0, 61, 16, 0, 1, 'tail'), (17.5, 63, 15, 1, 1, 'short'), (47.0, 63, 15, 2, -1, 'puff'),
            (56.5, 61, 16, 3, -1, 'short')],
    True: [(9.0, 62, 17, 0, 1, 'tail'), (16.0, 64, 15, 1, 1, 'short'), (48.5, 64, 15, 2, -1, 'puff'),
           (55.5, 62, 17, 3, -1, 'short')],
}
BODY = [col('#20234A'), col('#1A1C3C'), col('#262250'), col('#1C2448')]
DSKIN = [col('#3C2430'), col('#2E1C26'), col('#4A2C30'), col('#36202C')]


def dancer(im, x, fy, h, shade, way, style, t, i, art):
    """A dancer seen from behind, facing the booth: round head, ears, shoulders wider than the head, arms in a V
    that rises with hands(t)."""
    up = hands(t)
    sway = [0, 1, 0, -1][(t // 2 + i) % 4] * (0.6 if 7 <= t <= 26 else 0)
    bob = (1 if (t % 2 == 1 and 5 <= t <= 12) else 0) - jump(t)
    cx = x + sway
    sc = h / 16
    hy = fy - h + 2.3 * sc + bob
    head = disc(cx, hy, 1.85 * sc)
    ears = disc(cx - 1.9 * sc, hy + .3, .7) | disc(cx + 1.9 * sc, hy + .3, .7)
    neck = seg(cx, hy + 1.5 * sc, cx, hy + 3 * sc, 1.6 * sc)
    sy = hy + 3.4 * sc
    torso = poly([(cx - 3.0 * sc, sy + .6), (cx - 2.2 * sc, sy - .3), (cx + 2.2 * sc, sy - .3),
                  (cx + 3.0 * sc, sy + .6), (cx + 2.3 * sc, sy + 6.5 * sc), (cx - 2.3 * sc, sy + 6.5 * sc)])
    hip = sy + 6.5 * sc
    legs = (seg(cx - 1.3 * sc, hip, cx - 1.6 * sc - .3 * sway, fy - .5 + bob * .0 - jump(t), 1.8 * sc) |
            seg(cx + 1.3 * sc, hip, cx + 1.6 * sc + .3 * sway, fy - .5 - jump(t), 1.8 * sc))
    arms = np.zeros((N, N), bool)
    for side in (-1, 1):
        sxx = cx + side * 2.5 * sc
        # low: elbows out, hands near the shoulders (a groove); high: a V, forearms nearly upright
        ex = sxx + side * (2.0 - .7 * up) * sc
        ey = sy + (2.6 - 5.4 * up) * sc
        hx2 = sxx + side * (1.3 - .1 * up) * sc
        hy2 = sy + (-.6 - 6.0 * up) * sc
        arms |= seg(sxx, sy + .3, ex, ey, 1.6 * sc) | seg(ex, ey, hx2, hy2, 1.5 * sc)
    hair = np.zeros((N, N), bool)
    if style == 'tail':
        hair = disc(cx, hy - .3, 1.9 * sc) & (CY < hy + .6) | seg(cx + .2, hy, cx + .6, hy + 3.6 * sc, 1.4 * sc)
    elif style == 'puff':
        hair = disc(cx, hy - .6 * sc, 2.4 * sc)
    else:
        hair = disc(cx, hy - .3, 1.95 * sc) & (CY < hy + .8)
    me = head | ears | neck | torso | legs | arms | hair
    im = over(im, torso | legs | arms, BODY[shade])
    im = over(im, head | ears | neck, DSKIN[shade])
    im = over(im, hair, col('#120C18'))
    # light only on the edge towards the sun and on top: crowns, shoulders, hands
    toward = me & ~np.roll(me, -way, axis=1) & (CY < hy + 5 * sc)
    im = over(im, tops(me), col('#FFB070'), .55)
    im = over(im, toward & ~tops(me), col('#F08A70'), .35)
    # a long soft shadow on the deck, towards us
    return im, me


def shadows(im, t, art):
    """Short soft shadows of the dancers on the deck, falling towards us."""
    for x, fy, h, shade, way, style in DANCERS[art]:
        for j in range(1, 4):
            y = fy + j - 1
            if y < N:
                a = .35 * (1 - j / 4)
                xs = int(round(x - way * j * .6))
                im[y, max(0, xs - 1):xs + 2] = im[y, max(0, xs - 1):xs + 2] * (1 - a)
    return im


# ---- the pigeon: on the railing, bobbing its head on the beat; it circles once at the drop

PIGEON = {  # facing left, towards the booth; h head, e eye, n neck, b body, w wing, t tail, f feet
    'still': ['.eh....', 'khn....', '..nbbb.', '..bwwwt', '...f.f.'],
    'bob':   ['.......', '.eh....', 'khnbbb.', '..bwwwt', '...f.f.'],
    'fly_up': ['...ww..', '.eh.ww.', 'khbbbbt', '.......', '.......'],
    'fly_dn': ['.......', '.eh....', 'khbbbbt', '...www.', '....w..'],
}
PIGEON_KEY = {'h': '#A8AAC6', 'e': '#1A1220', 'k': '#6A5A6A', 'n': '#7CC4A4', 'b': '#DCDAE4', 'w': '#8A8AA8',
              't': '#4C4C66',
              'f': '#E06A5A'}


def pigeon_at(t, k, art):
    """(x, y, sprite name, facing right) of the pigeon's top left: on the railing, or on its one circle."""
    px, py = LAY[art]['perch']
    a, b = FLIGHT
    if a <= t < b:
        u = (t - a + .5) / (b - a)
        R, way = LAY[art]['radius'], LAY[art]['way']
        x = px + way * R * 1.15 * math.sin(2 * math.pi * u) + LAY[art]['shift'] * math.sin(math.pi * u)
        y = py - R + R * math.cos(2 * math.pi * u) - LAY[art]['lift'] * math.sin(math.pi * u)   # a little lift
        right = way * math.cos(2 * math.pi * u) > 0
        return int(round(x)) - 3, int(round(y)) - 4, 'fly_up' if t % 2 else 'fly_dn', right
    return px - 3, py - 5, 'bob' if k % 3 == 0 else 'still', False


def pigeon(im, t, k, art):
    x, y, name, right = pigeon_at(t, k, art)
    for j, row in enumerate(PIGEON[name]):
        for i, ch in enumerate(row[::-1] if right else row):
            if ch != '.' and 0 <= x + i < N and 0 <= y + j < N:
                im[y + j, x + i] = col(PIGEON_KEY[ch])
    return im


# ---- a frame

def frame(k, art):
    t = tau(k)
    L = LAY[art]
    im = sky(art)
    im = sun(im, t, art)
    im = city(im, t, art)
    for x0, x1, top, kind in L['towers']:
        im = tower(im, x0, x1, top, kind, t, art)
    im = windows(im, t, art)
    im = railing(im, art)
    im = deck(im, art)
    im = festoon(im, art)
    if art:
        im = palm(im, 4, 53, art)
        im = palm(im, 59, 53, art, mirror=True)
    im = booth(im, t, k, art)
    im = dj(im, t, art)
    im = gear(im, t, k, art, knob=(dj_pose(t)[0] == 'knob' and t % 2 == 1))
    im = pigeon(im, t if not (FLIGHT[0] <= t < FLIGHT[1]) else t, k, art)
    im = shadows(im, t, art)
    for i, d in enumerate(DANCERS[art]):
        im, _ = dancer(im, *d, t, i, art)
    out = {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}
    if not art:                                                # nothing beside the clock may change
        still = frame_still()
        for y in range(28):
            for x in range(10, 55):
                if out[(x, y)] != still[(x, y)]:
                    CLIPPED.add((k, x, y))
                out[(x, y)] = still[(x, y)]
    return out


CLIPPED = set()                     # face pixels that drew something into the still sky: there should be none


@functools.lru_cache(maxsize=None)
def frame_still():
    """The face's sky and what is still in it, as at frame 0."""
    im = sky(False)
    im = sun(im, 0, False)
    im = city(im, 0, False)
    for x0, x1, top, kind in LAY[False]['towers']:
        im = tower(im, x0, x1, top, kind, 0, False)
    im = festoon(im, False)
    return {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


MOMENTS = (0, 4, 9, 15, 22, 30, 38, 44)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the sky': SKY})
    print('face pixels cut off beside the clock:', len(CLIPPED) or 'none')
    if CLIPPED:
        problems = problems + [f'{len(CLIPPED)} face pixels drawn into the still sky, e.g. {min(CLIPPED)}']
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
