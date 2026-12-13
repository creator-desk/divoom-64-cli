"""city-builder: City Builder, a screen from a city-building game of our own: a toy city on a
floating slab of land, seen at a slant from above, like a piece of cake on a plain turquoise ground.
Round-roofed market, school with a bell, glass office block and tall clock tower, houses in coral and
cream, a roundabout with a tree, a river with a bridge that spills over the cut edge, and one red tram.

The story, once a loop: frame 0 is the living city by day, the owner of the little yellow house asleep in
a deckchair under the clock tower. Evening comes, the chair is put away, the windows warm one by one and
the tram rides round the front. A big builder's glove taps the right-hand corner: the buildings squash down
into the ground in a wave and the roads roll up, until only grass, river and the yellow house are left.
In the morning its owner steps out, looks both ways and puts up the deckchair. Then the roads unroll, the
buildings spring up one after another, and the clock tower comes up last, right beside the chair.

How it is drawn: a solid is a height over the ground plan, height(u, v) (u runs down to the right, v down to
the left, one unit a pixel column), and solid() finds what each pixel sees of it. So a squash is the
same building with its height scaled. All poses
change on one beat of three frames, so nothing turns back within half a second (steady() and turns())."""
import copy
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import games_kit as gk  # noqa: E402
from games_kit import C, N, mix, rgb, hexc, noise, near_calm, sprite, at, text  # noqa: E402

SLUG = 'city-builder'
FRAMES = 48
SPEED = 200
META = {"title": "City Builder", "category": "creative",
        "description": "A toy city on a slab of land folds itself away at a tap, all but one stubborn little "
                       "house, and springs up again. #citybuilder #isometric #pixelart"}

GROUND = '#0A4C5C'                     # the plain turquoise the slab sits on
SHADE = '#083A49'                      # the slab's shadow on it
INK = '#1B2440'

# ---- when things happen (frames)

DUSK = 2                               # evening falls in five steps of two frames
DAWN = 23                              # and lifts again in four, on the beat
FALL = 14                              # the glove's finger comes down, and the wave starts
HOME = 26                              # the owner of the yellow house steps out
RISE = 33                              # the wave comes back, until the tower stands in frame 0
SETOFF = 40                            # the tram leaves
BEAT = 3                               # every pose is held for three frames, and all change on the same beat:
                                       # so where two buildings overlap, nothing can turn back within half a second
WAVE = (('office', 'tram', 0), ('school', 'cream', 1), ('market', 'coral', 2, 3), ('tower',))   # trees by number

# ---- colours: (lit side, shaded side) of a wall; (lit, shaded, ridge) of a roof

GRASS, GRASS2, LIP = '#8AD05A', '#7CC552', '#B4E87A'
ROAD, KERB, ROLL = '#9A9DB8', '#C9CADB', '#C4A8D4'
RAIL, BED = '#8A7C92', '#E2CFA6'
WATER, WATER2, FOAM = '#3FB4EC', '#63CBF6', '#D6F6FF'
GLASS, GLASS2 = '#5A8FC4', '#3F6CA4'   # a window by day, on the lit and on the shaded side
WARM, WARM2 = '#FFDC6A', '#FFC04A'     # and at night


FLOWERS = [(0.14, 0.22, '#FF9AB8'), (0.3, 0.1, '#FFF6EC'), (0.62, 0.14, '#FFD23E'), (0.69, 0.19, '#FFD23E'), (0.16, 0.66, '#FF9AB8'),
           (0.22, 0.71, '#FF9AB8'), (0.44, 0.62, '#FFF6EC'), (0.68, 0.94, '#FFD23E'), (0.82, 0.62, '#FF9AB8')]


class Canvas:
    """What each pixel shows: a colour by day, and how far a lamp behind it is turned up (0..1)."""

    def __init__(self):
        self.px = {}
        self.lamp = {}

    def put(self, x, y, c, lamp=None):
        if 0 <= x < N and 0 <= y < N:
            self.px[(x, y)] = c
            if lamp:
                self.lamp[(x, y)] = lamp
            else:
                self.lamp.pop((x, y), None)


class Plan:
    """Where everything stands, in ground units, on the face (a smaller slab, low at the back) and in the art."""

    def __init__(self, art):
        self.art = art
        if art:
            self.g, self.cx, self.y0, self.deep = 31, 32, 22, 8
            self.river, self.road, self.rail = (9, 13), (14, 17), 27.4
            self.ring = (18.5, 19.5, 4.9, 2.0)
            self.pond = (24.2, 24.2, 2.7)
            self.lots = {'market': (1, 1, 8, 8), 'school': (10, 1, 17, 7), 'office': (19, 1, 26, 8),
                         'coral': (1, 17, 7, 23), 'cream': (9, 18, 15, 23), 'tower': (0, 25, 5, 30),
                         'home': (13, 25, 18, 30)}
            self.high = {'market': 6, 'school': 8, 'office': 22, 'coral': 8, 'cream': 6, 'tower': 25, 'home': 4}
            self.trees = [(24, 11, 3), (18.5, 19.5, 4), (3, 14.5, 3), (9, 25, 3)]
            self.chair = (8.5, 29)
            self.tap = (56, 42)
        else:
            self.g, self.cx, self.y0, self.deep = 28, 29, 32, 4
            self.river, self.road, self.rail = (8, 11), (12, 15), 24.5
            self.ring = (16.5, 17.0, 4.3, 1.8)
            self.pond = (21.6, 21.6, 2.4)
            self.lots = {'market': (1, 1, 7, 7), 'school': (9, 1, 15, 6), 'office': (17, 1, 23, 7),
                         'coral': (1, 15, 6, 20), 'cream': (8, 16, 13, 20), 'tower': (0, 23, 4, 27),
                         'home': (11, 22, 16, 27)}
            self.high = {'market': 2, 'school': 4, 'office': 11, 'coral': 5, 'cream': 4, 'tower': 22, 'home': 4}
            self.trees = [(21.5, 9, 2), (16.5, 17, 3), (2, 12, 2)]
            self.chair = (7, 26)
            self.tap = (51, 47)

    def at(self, u, v, z=0):
        """The panel's point for a place on the ground plan, z pixels up."""
        return self.cx + u - v, self.y0 + (u + v) / 2 - z


# ---- solids

def solid(cv, plan, box, top, height, skin):
    """Paint what is seen of a solid over `box` (u0, v0, u1, v1) no higher than `top`. height(u, v): how high it
    stands there. skin(face, u, v, z): its colour, or (colour, lamp), on 'top', 'left' (lit) or 'right'."""
    u0, v0, u1, v1 = box
    for x in range(int(plan.cx + u0 - v1) - 1, int(plan.cx + u1 - v0) + 2):
        d = x + 0.5 - plan.cx
        # the ground line the column stands on: nothing is drawn below it
        s_end = min(2 * u1 - d, 2 * v1 + d)
        s_start = max(2 * u0 - d, 2 * v0 + d)
        if s_end - s_start < 0.4:
            continue
        low = math.ceil(plan.y0 + s_end / 2 - 0.5) - 1
        for y in range(int(plan.y0 + s_start / 2 - top) - 2, low + 1):
            base = 2 * (y + 0.5 - plan.y0)
            z = top + 0.6
            while z >= -0.6:
                s = base + 2 * z
                if s_start <= s <= s_end + 0.001:
                    u, v = (s + d) / 2, (s - d) / 2
                    h = height(u, v)
                    if h is not None and h >= z:
                        if h - z > 0.55 or s > s_end - 0.35 and z < h - 0.3:
                            face = 'left' if 2 * v1 + d <= 2 * u1 - d else 'right'
                        else:
                            face = 'top'
                        c = skin(face, u, v, low - y if face != 'top' else z)
                        if c:
                            cv.put(x, y, *(c if isinstance(c, tuple) else (c,)))
                        break
                z -= 0.2


def shadow(cv, plan, box, h, hold):
    """The soft shadow a building throws on the ground to its right."""
    u0, v0, u1, v1 = box
    reach = min(5, h * 0.42)
    for (x, y), c in list(cv.px.items()):
        d, s = x + 0.5 - plan.cx, 2 * (y + 0.5 - plan.y0)
        u, v = (s + d) / 2, (s - d) / 2
        if not (0 <= u <= plan.g and 0 <= v <= plan.g) or (x, y) in hold:
            continue
        t = 0.0
        while t <= reach:
            if u0 <= u - t <= u1 and v0 <= v + t * 0.55 <= v1:
                hold.add((x, y))
                cv.px[(x, y)] = mix(c, '#1F4A78', 0.34)
                break
            t += 0.5


def gable(box, wall, rise, along='u'):
    """A saddle roof: its ridge runs along u or v."""
    u0, v0, u1, v1 = box

    def h(u, v):
        t = (v - v0) / (v1 - v0) if along == 'u' else (u - u0) / (u1 - u0)
        return wall + rise * (1 - abs(2 * t - 1))
    return h


def building(cv, plan, name, sz, lamp):
    """One building, its height scaled by sz (a squash is also a little wider)."""
    box = plan.lots[name]
    if sz < 0.75:
        box = (box[0] - 0, box[1] - 0, box[2] + (1 if sz < 0.45 else 0), box[3] + (1 if sz < 0.45 else 0))
    u0, v0, u1, v1 = box
    wall = plan.high[name]
    art = plan.art
    hw = max(1, round(wall * sz))
    if sz > 1:
        hw = max(hw, wall + 1)
        sz = 1
    lu = lambda u: int(u - u0)                            # column on the lit side, from its far end
    rv = lambda v: int(v1 - v)                            # column on the shaded side, from the near corner
    real = lambda z: int(z * wall / hw + 0.01)   # the row it would be on a building at rest

    def win(face, night):
        return ((GLASS if face == 'left' else GLASS2), night) if night else (GLASS if face == 'left' else GLASS2)

    if name in ('coral', 'cream', 'home', 'school'):
        look = {'coral': ('#FFF0D6', '#E2B99C', '#FF7A5C', '#D04E48', '#FFA884', 4),
                'cream': ('#FFD9B8', '#D79C86', '#22B8AE', '#148488', '#6CE0CC', 4),
                'home': ('#FFE27A', '#E0A63C', '#E8467C', '#A82A62', '#FF86A8', 4),
                'school': ('#FFC27E', '#D6864E', '#7C6CF0', '#5646B8', '#AFA4FF', 4)}[name]
        rise = max(1, round(look[5] * (1 if art else 0.9) * sz))
        f = gable(box, hw, rise)
        mid = (v0 + v1) / 2

        def skin(face, u, v, z):
            if face == 'top' or face == 'left' and z > hw:
                if v < mid + 0.5:
                    return look[4]
                return look[2] if int((v1 - v) * 1.0) != 0 else mix(look[2], look[3], 0.45)
            if face == 'left':
                a, b, w = lu(u), real(z), int(u1 - u0)
                if name == 'school':
                    if a % 2 == 1 and b % 4 in (2, 3) and a < w:
                        return win(face, lamp)
                elif name == 'home':
                    if a in (3,) and 1 <= b <= 2:
                        return win(face, lamp)
                    if a == 1 and b <= 2:
                        return '#8A3A2C'
                elif a in (1, w - 2) and b % 4 in (2, 3) or a in (2, w - 1) and art and b % 4 in (2, 3) and w > 5:
                    return win(face, lamp)
                return look[0]
            a, b = rv(v), real(z)
            if z > hw + rise * (1 - abs(2 * (v - v0) / (v1 - v0) - 1)) - 1 and z >= hw:
                return look[3]
            if a in (2, 3) and b <= 2 and name != 'home':
                return '#7A3E3C' if name != 'cream' else '#2E5E8C'
            if name == 'home' and a in (2,) and 1 <= b <= 2:
                return win(face, lamp)
            return look[1]
        solid(cv, plan, box, hw + rise, f, skin)
        if sz > 0.75 and name == 'school':                # the bell in its little open frame
            x, y = plan.at((u0 + u1) / 2 + 0.5, mid, hw + rise)
            x, y = int(x), int(y)
            for j, row in enumerate(('RRRrr', 'wYyow', 'wyyow', 'WdddW')):
                for i, ch in enumerate(row):
                    cv.put(x - 2 + i, y - 3 + j, {'R': '#AFA4FF', 'r': '#7C6CF0', 'w': '#FFF0D6', 'W': '#FFC27E', 'Y': '#FFF2A0',
                                                  'y': '#FFC936', 'o': '#E8942C', 'd': '#B86E48'}[ch])
        if sz > 0.75 and name in ('home', 'coral'):       # a chimney
            x, y = plan.at(u0 + 1.5, mid - 0.5, hw + rise)
            for dy in range(-2, 1):
                cv.put(int(x), int(y) + dy, '#FFF0D6' if dy == -2 else '#D98A70')
                cv.put(int(x) + 1, int(y) + dy, '#D9B8A0' if dy == -2 else '#A85C54')
    elif name == 'market':                                # a barrel roof in broad stripes over an open front
        rise = max(1, round((5 if art else 3) * sz))

        def f(u, v):
            t = 2 * (v - v0) / (v1 - v0) - 1
            return hw + rise * math.sqrt(max(0, 1 - t * t))

        def skin(face, u, v, z):
            if face == 'top' or face == 'left' and z > hw:
                stripe = int(u - u0) // 2 % 2
                t = (v - v0) / (v1 - v0)
                c = ('#FFD23E', '#FFF8E4')[stripe]
                return mix(c, '#FFFFFF', 0.4) if 0.3 < t < 0.5 else c if t < 0.85 else mix(c, '#C87838', 0.35)
            if face == 'left':
                a, b = lu(u), real(z)
                if b >= wall - 1:
                    return '#F2654E'
                return ('#FFE9C8' if a in (0, int(u1 - u0) - 1) else win(face, lamp) if a % 2 else ('#4A4C8C', lamp))
            a, b = rv(v), real(z)
            return ('#D88A3A' if b >= wall else '#3E5C94' if 1 < a < v1 - v0 - 2 and b < wall - 1 else '#D9B48E')
        solid(cv, plan, box, hw + rise, f, skin)
    elif name == 'office':
        def skin(face, u, v, z):
            if face == 'top':
                edge = u - u0 < 1 or v - v0 < 1 or u1 - u < 1 or v1 - v < 1
                return '#F4FCFF' if edge else '#8FD8A0' if art or sz == 1 else '#B8E4EC'
            b = real(z)
            a = lu(u) if face == 'left' else rv(v)
            w = int(u1 - u0 if face == 'left' else v1 - v0)
            if b >= wall - 1 or b == 0:
                return '#E4F6FC' if face == 'left' else '#86A8D0'
            if b % 3 == 0:
                return '#C4ECFA' if face == 'left' else '#5484C4'
            if w > 6 and a == w // 2 and w % 2:
                return '#C4ECFA' if face == 'left' else '#5484C4'
            cell = min(a, w - 1) * (3 if w > 6 else 2) // w
            on = lamp and noise(cell, b // 3 + (9 if face == 'left' else 0), 8) > 0.36
            sheen = abs((a + b) - (w + wall * 0.42)) < 1.6
            c = ('#A8ECFF' if sheen else '#4CBCEA') if face == 'left' else '#2C68B4'
            return (c, lamp) if on else c
        solid(cv, plan, box, hw, lambda u, v: hw, skin)
    elif name == 'tower':
        cap = max(1, round(4 * sz))

        def skin(face, u, v, z):
            if face == 'top':
                return '#FFE88C'
            b = real(z)
            a = lu(u) if face == 'left' else rv(v)
            if b >= wall - 1:
                return '#FFF8E4' if face == 'left' else '#D8A890'
            if b == wall - 9 or b == 0:
                return '#FFD9A0' if face == 'left' else '#B87468'
            if a == int(u1 - u0) // 2 and b % 5 in (2, 3) and b < wall - 10:
                return win(face, lamp)
            return '#FF9A6E' if face == 'left' else '#C05A5C'
        solid(cv, plan, box, hw, lambda u, v: hw, skin)
        half = (u1 - u0) / 2 + 0.01

        def dome(u, v):                                   # a rounded copper cap, so no spire
            r = max(abs(u - (u0 + u1) / 2), abs(v - (v0 + v1) / 2)) / half
            return cap * math.sqrt(max(0, 1 - r * r))
        up = copy.copy(plan)
        up.y0 -= hw
        mid = (u0 + u1 - v0 - v1) / 2
        solid(cv, up, box, cap, dome, lambda face, u, v, z:
              '#A8F0D4' if u - v < mid - 1.6 else '#3CC8A4' if u - v < mid + 1 else '#1F8F84')
        if sz > 0.75:                                     # the clock: one round dial across the lit side
            x, y = plan.at((u0 + u1) / 2, v1, hw - 4)
            x, y = int(x), int(y)
            dial = ['.###.', '##k##', '##k##', '###k#', '.###.'] if art else ['.##.', '##k#', '#k##', '.##.']
            for j, row in enumerate(dial):
                for i, ch in enumerate(row):
                    if ch != '.':
                        cv.put(x - 2 + i, y - 2 + j, '#FFFDF0' if ch == '#' else INK, lamp * 0.8 if lamp and ch == '#' else None)


def tree(cv, plan, u, v, r, sz):
    """A round toy tree on a short trunk."""
    x, y = plan.at(u, v)
    x, y = int(x), int(y)
    r = max(1, r * sz)
    up = round(r) + 1
    for j in (0, 1, 2):
        cv.put(x, y - j, '#8A5A3C')
    for dy in range(-int(r) - 1, int(r) + 2):
        for dx in range(-int(r) - 1, int(r) + 2):
            if math.hypot(dx, dy) <= r * 0.95:
                q = (dx + dy * 1.2) / r
                cv.put(x + dx, y - up + dy, '#9BE85E' if q < -0.75 else '#3FAE58' if q < 0.55 else '#23805A')


# ---- the land

def land(plan, road):
    """The slab with its river, and the roads unrolled to `road` (0: none, 1: all of them)."""
    cv = Canvas()
    g = plan.g
    r0, r1 = plan.river
    a0, a1 = plan.road
    cu, cv_, big, small = plan.ring
    for y in range(N):
        for x in range(N):
            d, s = x + 0.5 - plan.cx, 2 * (y + 0.5 - plan.y0)
            u, v = (s + d) / 2, (s - d) / 2
            if 0 <= u <= g and 0 <= v <= g:
                c = GRASS if (int(u / g * 7.99) + int(v / g * 7.99)) % 2 else GRASS2
                bend = 0.9 * math.sin(u / g * 6.0)
                wet = r0 + bend <= v <= r1 + bend
                if wet:
                    c = WATER2 if v < r0 + bend + 1 else WATER
                elif r0 + bend - 0.9 <= v < r0 + bend:
                    c = '#E8D49A'
                ring = math.hypot(u - plan.pond[0], v - plan.pond[1]) / plan.pond[2]
                if ring < 1:
                    c = '#E8D49A' if ring > 0.78 and u + v < 2 * plan.pond[0] else WATER2 if u - v < -0.6 else WATER
                c = roads(plan, u, v, road, c, wet)
                if c in (GRASS, GRASS2):
                    for fu, fv, col in FLOWERS:
                        if abs(u - fu * g) < 0.55 and abs(v - fv * g) < 0.55:
                            c = col
                if u > g - 0.8 and not wet or v > g - 0.8:
                    c = mix(c, LIP, 0.55)
                cv.put(x, y, c)
                continue
            # the cut edge: lit on the left, in shade on the right
            e = g + d if d < 0 else g - d
            if not 0 < e:
                continue
            side = 'left' if d < 0 else 'right'
            foot = plan.y0 + g - abs(d) / 2
            z = y + 0.5 - foot
            if 0 <= z < plan.deep:
                q = z / plan.deep
                along = g - abs(d)
                wave = noise(int(along) // 3, 1 if d < 0 else 2, 5) * 0.22
                if z < 1:
                    c = '#4FA244' if side == 'left' else '#34804A'
                elif q < 0.42 + wave:
                    c = '#E0A066' if side == 'left' else '#A8684E'
                elif q < 0.78 + wave / 2:
                    c = '#B8704A' if side == 'left' else '#82483F'
                else:
                    c = '#8A4E40' if side == 'left' else '#5E3440'
                if plan.art and 1.5 < z and noise(int(along) // 2, int(z) // 2, 3) > 0.9:
                    c = mix(c, '#FFE4B8', 0.4)
                if side == 'right':
                    v = g - d
                    bend = 0.9 * math.sin(6.0)
                    if r0 + bend <= v <= r1 + bend:
                        c = WATER2 if z < 1 else WATER if int(v * 1) % 2 else '#8ADCFA'
                        if z > plan.deep - 1.5:
                            c = FOAM
                cv.put(x, y, c)
    return cv


def roads(plan, u, v, t, c, wet):
    """The road, tram bed or bridge at (u, v), where it is unrolled so far; else c."""
    g, (a0, a1), q = plan.g, plan.road, plan.rail
    cu, cw, big, small = plan.ring
    # each way: (how far along it this place is, 0..1; its colour)
    hits = []
    far = math.hypot(u - cu, v - cw)
    if a0 <= v <= a1 and u <= q:                          # beside the river, from the tram street to the far side
        hits.append(((q - u) / q, KERB if v < a0 + 0.8 else ROAD))
    if small <= far <= big:                               # the roundabout
        hits.append((0.2 + 0.5 * (math.atan2(v - cw, u - cu) % (2 * math.pi)) / (2 * math.pi), KERB if far > big - 0.7 or far < small + 0.6 else ROAD))
    if abs(v - cw) <= 1.5 and cu + big - 1 <= u <= q:      # from it to the tram street
        hits.append((0.2 * (q - u) / (q - cu), ROAD))
    if abs(u - cu) <= 1.5 and a1 - 1 <= v <= cw - big + 1:  # and to the river road
        hits.append((0.35 + 0.1 * (v - a1) / 3, ROAD))
    m = plan.lots['school'][0] - 1.5
    if abs(u - m) <= 1.3 and 0 <= v <= a0 + 0.5:           # over the bridge, between the market and the school
        hits.append((0.75 + 0.25 * (1 - v / a0), '#F0DCB4' if wet else ROAD))
    if max(u, v) >= q and max(u, v) < q + 3 and u >= q - (9 if plan.art else 8):
        w = max(u, v)   # the tram street, round the front corner
        along = (v if w == u else g + (g - u)) / (2 * g)
        rail = int((w - q)) in (0, 2)
        hits.append((along, RAIL if rail else BED))
    for along, col in hits:
        if along <= t:
            return ROLL if t < 1 and along > t - 0.07 else col
    return c


# ---- the tram, the smoke, the owner of the yellow house

def tram_at(plan, k):
    """How far along its street the tram is in frame k: it waits, rides round the front corner, waits."""
    k = k + FRAMES if k < FALL + 6 else k
    return 5 + 2 * max(0, min(k, FRAMES + FALL - 2) - SETOFF)


def tram(cv, plan, dist, sz, lamp):
    g, q = plan.g, plan.rail
    long, h = (9, 6) if plan.art else (8, 5)
    if dist + long / 2 <= g - 1:                           # coming down the right-hand side
        box = (q, dist, q + 3, dist + long)
    else:
        u = g - 1 - (dist - (g - 1 - long / 2))
        u = min(u, q + 3 - long)
        u = max(u, q - (8 if plan.art else 7))
        box = (u, q, u + long, q + 3)
    hh = max(1, round(h * sz))
    u0, v0, u1, v1 = box
    along_v = v1 - v0 > u1 - u0

    def skin(face, u, v, z):
        if face == 'top':
            return '#FFF0E0' if (abs(u - (u0 + u1) / 2) < 0.7 and along_v or abs(v - (v0 + v1) / 2) < 0.7 and not along_v) else '#FF6A60'
        z = int(z / sz)
        a = int(u - u0) if face == 'left' else int(v1 - v)
        n = int(u1 - u0) if face == 'left' else int(v1 - v0)
        if z == 0:
            return '#4A2444'
        if z == h - 1:
            return '#FF6A60' if face == 'left' else '#D03848'
        if z >= h - 3:
            pane = '#BFE8FA' if a % 3 < 2 or n < 4 else '#C6DCE6'     # the posts are faint, or they would flicker as it rides
            return (pane if face == 'left' else mix(pane, '#5890C8', 0.4), lamp)
        return '#F03848' if face == 'left' else '#B82440'
    solid(cv, plan, box, hh, lambda u, v: hh, skin)


def person(plan, k):
    """The owner and the deckchair in frame k: (sprite, x, y of its feet) or None, at the house or by the tower."""
    pal = {'h': '#5A2E22', 'f': '#E8A878', 'b': '#3C6CF0', 'B': '#274AB0', 'l': '#FFF4E0', 'L': '#D8C8C0', 'r': '#FF5A6E', 'w': '#FFF8EC',
           'q': '#8A5A3C', 'k': INK}
    LEFT = ['.hhh.', 'hhhh.', 'fkfh.', '.ff..', '.bbb.', '.bbf.', '.BB..', '.BB..']
    RIGHT = ['.hhh.', '.hhhh', '.hfkf', '..ff.', '.bbb.', '.fbb.', '..BB.', '..BB.']
    CARRY = ['.hhh...', '.hhhh..', '.hfkf..', '..ff..r', '.bbbbrw', '.bbbfwr', '..BBrw.', '.B.B.r.']
    SIT = ['r.hhh...', 'wrhhh...', 'rwhff...', '.rfbb...', '.wrbbf..', '.qwrBBBB', '.q.wrrwq', '.q....q.']
    cx, cy = plan.at(*plan.chair)
    cx, cy = int(cx), int(cy)
    u0, v0, u1, v1 = plan.lots['home']
    dx, dy = plan.at(u0 + 1, v1 + 1)
    dx, dy = int(dx), int(dy)
    if k < 5 or k >= RISE + 3:
        pose, x, y = SIT, cx, cy
    elif k < 8:
        pose, x, y = CARRY, cx + 1, cy
    elif k < HOME:
        return None
    elif k < HOME + BEAT:
        pose, x, y = LEFT, dx - 1, dy
    elif k < HOME + 2 * BEAT:
        pose, x, y = RIGHT, dx - 1, dy
    else:
        pose, x, y = CARRY, cx + 1, cy
    return at(sprite(pose, pal), x - len(pose[0]) // 2, y - len(pose) + 1)


def smoke(d, plan, k):
    """Slow curls from the yellow house's chimney: each puff rises a pixel a beat and thins out."""
    u0, v0, u1, v1 = plan.lots['home']
    x, y = plan.at(u0 + 1.5, (v0 + v1) / 2 - 0.5, plan.high['home'] + 4)
    for start in range(0, FRAMES, 12):
        i = (k - start) % FRAMES // BEAT
        if i > 8:
            continue
        cx, cy = int(x) + (0, 0, 1, 1, 2, 2, 1, 1, 0)[i], int(y) - 4 - i
        for dx, dy in (((0, 0), (1, 0), (0, 1), (1, 1)) if i < 2 else ((0, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (2, 1))):
            p = (cx + dx, cy + dy)
            if plan.art or p[1] >= 28:
                d[p] = mix(d[p], '#FFF6EC', (0.8, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1)[i])


def dust(cv, plan, name, j):
    """Two small puffs at the foot of a building that has just sprung up, j frames ago."""
    u0, v0, u1, v1 = plan.lots[name]
    for (u, v), way in (((u0, v1), -1), ((u1, v0), 1)):
        x, y = plan.at(u, v)
        x, y = int(x) + way * (1 if j < 3 else 2) - (way < 0), int(y) - (j >= 3)
        blob = ((0, 0), (1, 0), (0, -1), (1, -1), (way > 0, -2)) if j < 3 else ((0, 0), (1, -1))
        for dx, dy in blob:
            if (x + dx, y + dy) in cv.px:
                cv.put(x + dx, y + dy, '#FFF6EC' if dy else '#E4DCE4')


GLOVE = ['.kkk..........',
         'kYyykk........',
         'kyyyyykk......',
         '.kkyyyyykkkk..',
         '...kkyyyyyyyk.',
         '..kkkyyyyyyyyk',
         '.kyyyyyoyyyyyk',
         '.kyyyooyyyyyyk',
         '..kkyyyoyyyyok',
         '.kyyyooyyyyook',
         '.kkkyyyyyooorR',
         '...kkkkooorrRR',
         '......kkkrrRRR',
         '.........krRRR',
         '..........kRRR']


def glove(plan, k):
    """The builder's big glove: in from the corner of the panel, a tap, and away."""
    far = 6 if plan.art else 9
    away = {2: far, 3: 3, 4: 0, 5: 0, 6: 3, 7: far}.get((k + 1) // BEAT)
    if away is None:
        return {}
    pal = {'k': '#A8601C', 'y': '#FFC83C', 'Y': '#FFF0A8', 'o': '#E8A02C', 'r': '#FF6A60', 'R': '#D84458'}
    x, y = plan.tap
    return at(sprite(GLOVE, pal), x - 4 + away, y + away)


# ---- when each thing stands

def size(thing, k):
    """How high a thing stands in frame k, 0 to 1, and a little over while it bounces."""
    turn = next(i for i, group in enumerate(WAVE) if thing in group)
    down, up = FALL + BEAT * min(turn, 2), RISE + BEAT * turn
    if down <= k < up:
        return (0.55, 0.25, 0)[min(2, (k - down) // BEAT)]
    if k >= up:
        return (0.4, 1.1, 1)[min(2, (k - up) // BEAT)]
    return 1


def ramp(k, start, frames):
    return max(0.0, min(1.0, (k - start + 1) / frames))


def evening(k):
    """How dark it is, 0 to 1."""
    if k < DAWN:
        return math.ceil(ramp(k, DUSK, 10) * 5) / 5
    return (0.75, 0.45, 0.2, 0)[min(3, (k - DAWN) // BEAT)]


def lamps(i, k):
    """How far the lamps of thing i are turned up: each comes on over five frames, at its own time."""
    t = ramp(k, 3 + i, 5)
    return (round(t * 5) / 5) * (0 if k >= 30 else 1 if k < 24 else 1 - (k - 23) / 7)


def score(k):
    """How many live here: it falls and rises with the wave, a step every three frames."""
    if k < FALL:
        return 240
    if k < RISE:
        return (186, 120, 52, 1)[min(3, (k - FALL) // 3)]
    return (34, 98, 175, 240)[min(3, (k - RISE) // 4)]


def night(c, e):
    """A colour in the evening: through a rosy glow at 0.4 to a deep clear blue at 1, never grey."""
    if not e:
        return c
    r, g, b = rgb(c)
    rosy = hexc((r * 0.96 + 10, g * 0.84 + 4, b * 0.70 + 16))
    blue = hexc((r * 0.50 + 6, g * 0.54 + 12, b * 0.62 + 70))
    return mix(c, rosy, e / 0.4) if e < 0.4 else mix(rosy, blue, (e - 0.4) / 0.6)


def frame(k, art):
    plan = Plan(art)
    d = {(x, y): GROUND for x in range(N) for y in range(N)}
    # the slab's own shadow
    for (x, y) in d:
        dx, dy = x + 0.5 - plan.cx, y + 0.5 - (plan.y0 + plan.g / 2 + plan.deep)
        if dx > 0 and abs(dx - 3) / (plan.g + 2) + abs(dy) / (plan.g / 2 + 2) < 1 and (art or not near_calm(x, y)):
            d[(x, y)] = SHADE
    high = {name: size(name, k) for group in WAVE for name in group}
    glowing = ('office', 'tram', 'market', 'school', 'cream', 'home', 'coral', 'tower')      # the order the windows light in
    high['home'] = 1
    out, back = ramp(k, FALL, 12), ramp(k, RISE - 2, 11)
    cv = land(plan, 1 - out if k < RISE - 2 else back)
    hold = set()
    for name, box in plan.lots.items():
        if high[name]:
            shadow(cv, plan, box, plan.high[name] * min(1, high[name]), hold)
    items = []
    for turn, group in enumerate(WAVE):
        j = k - RISE - BEAT * turn
        for name in group:
            if 0 <= j < 2 * BEAT and name in plan.lots:
                items.append((sum(plan.lots[name]) + 0.5, lambda n=name, j=j: dust(cv, plan, n, j)))
    for name, (u0, v0, u1, v1) in plan.lots.items():
        if high[name]:
            i = glowing.index(name) * 0.8
            items.append((u0 + v0 + u1 + v1, lambda n=name, i=i: building(cv, plan, n, high[n], lamps(i, k))))
    for i, (u, v, r) in enumerate(plan.trees):
        if high.get(i):
            items.append((2 * (u + v), lambda t=(u, v, r), s=high[i]: tree(cv, plan, *t, s)))
    tz = high['tram']
    if tz:
        items.append((999, lambda: tram(cv, plan, tram_at(plan, k), tz, lamps(1, k))))
    for _, draw in sorted(items, key=lambda q: q[0]):
        draw()
    who = person(plan, k)
    for p, c in (who or {}).items():
        cv.put(*p, c)
    e = evening(k)
    for p, c in cv.px.items():
        c = night(c, e)
        if cv.lamp.get(p):
            c = mix(c, WARM, cv.lamp[p])
        elif cv.lamp:                                     # what stands beside a lit window takes a little of it
            near = max(cv.lamp.get((p[0] + a, p[1] + b), 0) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            c = mix(c, WARM2, 0.22 * near)
        d[p] = c
    smoke(d, plan, k)
    for p, c in glove(plan, k).items():
        if p in d:
            d[p] = c
    if art:
        little = sprite(['..rr..', '.rrrr.', 'rrrrrr', '.wwkw.', '.wwkw.'], {'r': '#FF7A5C', 'w': '#FFF0D6', 'k': INK})
        s = str(score(k))
        d.update(at(little, 42, 2))
        d.update(text(s, 62 - gk.text_width(s), 2, '#FFF8E4'))
    return d


def luma(c):
    r, g, b = rgb(c)
    return 0.299 * r + 0.587 * g + 0.114 * b


def turns(frames, step=12):
    """The pixels that turn back within half a second: a change of `step` luma or more and its opposite
    within two frames. {pixel: the frames where it does}."""
    n, out = len(frames), {}
    for p in frames[0]:
        l = [luma(f[p]) for f in frames]
        for k in range(n):
            a = l[(k + 1) % n] - l[k]
            if abs(a) < step:
                continue
            for j in (1, 2):
                b = l[(k + 1 + j) % n] - l[(k + j) % n]
                if a * b < 0 and abs(b) >= step:
                    out.setdefault(p, []).append(k)
    return out


def steady(frames, step=10):
    """Where a pixel would turn back within half a second, the frames between keep the colour before them or
    take the one after: whichever leaves fewer turns, and then whichever looks more like the pixels round it."""
    n, held = len(frames), 0

    def bad(l):
        out = []
        for k in range(n):
            a = l[(k + 1) % n] - l[k]
            if abs(a) >= step:
                for j in (1, 2):
                    b = l[(k + 1 + j) % n] - l[(k + j) % n]
                    if a * b < 0 and abs(b) >= step:
                        out.append((k, j))
                        break
        return out

    def alike(p, ks, c):
        here = rgb(c)
        return sum(sum(abs(a - b) for a, b in zip(here, rgb(frames[k][q]))) < 60 for k in ks
                   for q in ((p[0] + i, p[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j) if q in frames[k])
    for p in frames[0]:
        for _ in range(30):
            seq = [f[p] for f in frames]
            lum = [luma(c) for c in seq]
            now = bad(lum)
            if not now:
                break
            k, j = now[0]
            ks = [(k + i) % n for i in range(1, j + 1)]
            best = None
            for c in (seq[k], seq[(k + j + 1) % n]):
                trial = list(lum)
                for i in ks:
                    trial[i] = luma(c)
                score = (-len(bad(trial)), alike(p, ks, c))
                if best is None or score > best[0]:
                    best = (score, c)
            for i in ks:
                frames[i][p] = best[1]
            held += 1
    return held


def movie():
    """Both versions' frames, {art: frames}, in one palette of 238 colours: fitted first, then held steady, so
    that the fitting cannot bring a turn back."""
    both = {art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)}
    gk.fit_palette(both[False] + both[True], 238, keep={GROUND, SHADE, WARM})
    for art, frames in both.items():
        held = steady(frames)
        print('art' if art else 'face', 'held:', held, 'pixels turning back:', len(turns(frames)))
    return both


MOVIE = {}


def paint(v):
    """What never changes goes into the backdrop, the rest into one layer."""
    if not MOVIE:
        MOVIE.update(movie())
    frames = MOVIE[v.art]
    moving = [dict() for _ in frames]
    for p in frames[0]:
        cs = [f[p] for f in frames]
        v.back.put(*p, C(cs[0]))
        if len(set(cs)) > 1:
            assert v.art or not (p[1] < 28 and 10 <= p[0] <= 54), f'{p} changes beside the clock'
            for k, c in enumerate(cs):
                moving[k][p] = c
    v.anim('city', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = gk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep={GROUND, SHADE},
                                 background={"gradient": [GROUND, GROUND]})
    gk.finish(problems, code)
