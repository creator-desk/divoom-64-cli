"""speedboat-slalom: Speedboat Slalom, a screen from a boat race of our own. A mountain lake at noon in high summer,
seen from above its near end: snowy peaks, pines along the far shore, a beach with striped parasols, and fat red and
yellow inflatable buoys that lead from the far bend to a floating finish line of pennants close to us.

The story, once a loop: the course lies empty. Three round-nosed toy boats come round the wooded point, purple, mint
and coral, and lean from turn to turn. The purple boat cuts too close: the buoy gives way, springs back and shoves it
off in a spin, and it comes to rest stern first, its driver shrugging. The mint boat swerves and its driver's straw
hat sails off on to the buoy. The coral boat slips through the gap with a fan of spray and crosses the line first,
arms up. The mint driver plucks the hat from the buoy in passing, the purple boat follows backwards, and their
wakes fade. In the art version a score line keeps the coral boat's place.

How it is drawn. A boat is a solid (Hull): a plan with a round nose and a flat stern, its side flared, its deck
rising to the bow. boat() looks along each pixel's line of sight for the first place it meets that solid, so a boat can
be printed at any heading, size and lean with the light always from the upper left. The drivers are drawn from
strings at three sizes and set in the cockpit, behind whatever of the hull is nearer to us.

How it is kept calm. Everything that moves does so on even frames only, so every pose lasts two frames and no pixel
can change and change back in less than 0.8 s. Only the spray uses the odd frames too, and an odd frame shows nothing
that neither frame beside it has. Wakes are broad bands, close in tone to the water, that open and fade once."""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageSequence  # noqa: E402
import games_kit as gk  # noqa: E402
from games_kit import C, N, DESIGNS, contrast, mix, rgb, near_calm, outlined, sprite, stops_colour, text  # noqa: E402

SLUG = 'speedboat-slalom'
FRAMES = 48
STEPS = FRAMES // 2
SPEED = 200
META = {"title": "Speedboat Slalom", "category": "creative",
        "description": "Three toy speedboats weave between fat buoys on a mountain lake: one bumps and spins, one loses "
                       "a straw hat, and the coral boat wins. #speedboat #summer #pixelart"}

INK = '#1C2148'
TEXT = ('#0A1840', '#5C0A38')                     # the series' daytime pair: the clock navy, the date plum
MIN_TEXT_CONTRAST = 4.5
SKY = [(0, '#8CD0F2'), (30, '#CDEEF4')]
SKY_ART = [(0, '#4CAEE8'), (22, '#C4ECF6')]
LAKE = [(0, '#8CE8DC'), (4, '#58D4D6'), (12, '#2CB4D0'), (24, '#1C90C4'), (42, '#1A72B4')]     # from the far shore to us
FOAM = ['#FFFFFF', '#DDF6F8', '#ACE4EE']


# ---- the boats

SIN, COS = 0.60, 0.80                             # the view's tilt: how much of depth and of height it shows


class Hull:
    """A boat's solid, `long` px from stern to nose: f runs forward, s to its side, z up."""

    def __init__(self, long):
        self.long, self.half = long, long * 0.26
        self.tall, self.rise = long * 0.22, long * 0.11

    def deck(self, f):
        return self.tall + self.rise * max(0.0, f / self.long + 0.15) ** 1.4 * 1.8

    def wide(self, f, z):
        """Half the hull's width f px forward of its middle, z px up: less at the water than at the rail."""
        u = 0.84 + 0.16 * min(1.0, max(0.0, z / self.tall))
        nose, stern = self.long / 2 * (0.5 + 0.5 * u), -self.long / 2
        if not stern <= f <= nose:
            return -1.0
        bend = self.long * 0.02
        w = math.sqrt(max(0.0, 1 - ((f - bend) / (nose - bend)) ** 2)) if f > bend else 1 - 0.10 * ((bend - f) / self.long * 2) ** 2
        if f < stern + 1.2:
            w -= 0.10
        return self.half * u * w

    def pit(self, f, s):
        """Whether a place on the deck is in the cockpit."""
        return math.hypot((f + self.long * 0.17) / (self.long * 0.23), s / (self.half * 0.68)) <= 1


TEAMS = {
    'coral':  {'hull': ('#FF9A80', '#F8604C', '#C63C50'), 'deck': '#FF7C64', 'rail': '#FFF2E0', 'mark': '#2468B0',
               'skin': ('#E2A070', '#C07C54'), 'hair': ('#7C4028', '#A85C34'), 'vest': ('#FFD83C', '#E8A020'), 'sign': 'wave'},
    'mint':   {'hull': ('#B4FAD8', '#6CE4B8', '#34AC94'), 'deck': '#90F0CC', 'rail': '#FFFFFF', 'mark': '#F47C4C',
               'skin': ('#FFD4B4', '#E8A88C'), 'hair': ('#CC5C28', '#F08C44'), 'vest': ('#F47C4C', '#C8503C'), 'sign': 'dot'},
    'purple': {'hull': ('#C49CFC', '#9460E4', '#6438AC'), 'deck': '#AC7CF4', 'rail': '#FFE8F4', 'mark': '#FFE060',
               'skin': ('#A8683C', '#7C4830'), 'hair': ('#2C2040', '#4C3860'), 'vest': ('#3CC8DC', '#2088B0'), 'sign': 'star'},
}
SCARF = ('#FFB02C', '#F0742C')
STRAW = ('#FFE9A4', '#F2C75C', '#C08A34')
PIT = '#3C3058'
GLASS = '#8CDCF4'

# what each boat carries on its side, or on its nose when it comes straight at us: for a large and a smaller boat
SIGNS = {'dot': (['.###.', '#####', '#####', '.###.'], ['###', '###']),
         'star': (['..#..', '#####', '.###.', '##.##'], ['.#.', '###']),
         'wave': (['.##..##.', '#..##..#'], ['.#.#.', '#.#.#'])}


def sign(team, long, way, lean):
    """Where a boat's shape lies on it: a set of pixels."""
    h, a = Hull(long), math.radians(way)
    sn, cs = math.sin(a), math.cos(a)
    if cs < -0.3 or long < 15:
        return set()
    if abs(sn) < 0.45:
        f, s, z = long * 0.30, 0, h.deck(long * 0.30)
    else:
        f, z = long * 0.10, h.tall * 0.52
        s = -h.wide(f, z) * (1 if sn > 0 else -1)
    x, d = f * sn + (s + lean * z) * cs, f * cs - (s + lean * z) * sn
    rows = SIGNS[TEAMS[team]['sign']][0 if long >= 20 else 1]
    ox, oy = round(x - (len(rows[0]) - 1) / 2), round(d * SIN - z * COS - (len(rows) - 1) / 2)
    tip = (cs / max(abs(sn), 0.3)) * SIN * (1 if sn > 0 else -1) * 0.5 if abs(sn) >= 0.45 else 0      # it follows the side
    return {(ox + i, oy + j + round((i // 2 * 2 + 1 - len(rows[0]) / 2) * tip)) for j, row in enumerate(rows) for i, c in enumerate(row) if c == '#'}


@functools.lru_cache(maxsize=None)
def hull(team, long, way, lean):
    """A boat without its driver at heading `way` (degrees: 0 towards us, 90 to the right): its pixels
    {(x, y): (colour, how near to us)} round the middle of its waterline."""
    h, t = Hull(long), TEAMS[team]
    a = math.radians(way)
    sn, cs = math.sin(a), math.cos(a)
    out = {}
    top = h.deck(long / 2) + 1
    reach = int(long * 0.62) + 2
    for y in range(-int(reach * 0.9 + top), reach):
        for x in range(-reach, reach + 1):
            z, last = top, None
            while z >= 0:
                d = (y + z * COS) / SIN
                f, s = x * sn + d * cs, x * cs - d * sn - lean * z
                w = h.wide(f, z)
                up = z - h.deck(f)                # the windscreen, a low curved pane ahead of the cockpit
                if 0 < up <= long * 0.12 and abs(s) < h.half * 0.74 and abs(f - long * 0.13 + long * 0.10 * (s / h.half) ** 2) < max(0.6, long * 0.03):
                    out[(x, y)] = ('#E4FBFF' if up > long * 0.07 or s * cs < 0 else GLASS, d)
                    break
                motor = -long / 2 - long * 0.09 <= f < -long / 2 and abs(s) < long * 0.075 and z < h.tall * 1.25
                if abs(s) <= w and z <= h.deck(f):
                    if last is not None and last > h.deck(f):              # from above: the deck
                        edge = min(w - abs(s), (long / 2 - f) * 1.2, f + long / 2)
                        if h.pit(f, s):
                            c = PIT
                        elif edge < max(0.9, long * 0.06):
                            c = t['rail']
                        else:
                            c = t['deck']
                    else:
                        # the side: which way it faces decides its tone
                        e = 0.5
                        slope = (h.wide(min(f + e, long / 2 * 0.98), z) - h.wide(f - e, z)) / (2 * e) if f > -long / 2 + 1.5 else 0
                        nf, ns = (-slope, math.copysign(1, s)) if f > -long / 2 + 0.8 or abs(s) > w - 0.4 else (-1, 0)
                        nx, nd = nf * sn + ns * cs, nf * cs - ns * sn
                        lit = (-0.75 * nx + 0.35 * nd) / math.hypot(nx, nd)
                        c = t['hull'][0 if lit > 0.62 else 1 if lit > -0.18 else 2]
                        if z > h.deck(f) - max(0.8, long * 0.045):
                            c = t['rail'] if lit > -0.18 else mix(t['rail'], t['hull'][2], 0.35)
                    out[(x, y)] = (c, d)
                    break
                if motor:
                    out[(x, y)] = ('#5C6488' if z > h.tall * 0.9 else '#3C4268', d)
                    break
                last = h.deck(f) + 1 if z > h.deck(f) and w >= abs(s) else None
                z -= 0.2
    for p in sign(team, long, way, lean):
        if p in out and out[p][0] != PIT:
            out[p] = (t['mark'], out[p][1])
    return out


# the drivers' heads at three sizes: a crown, then the face. The letters: h H hair, f g skin, K eyes, m mouth, w teeth
HEADS = {
    3: dict(wide=9, rows=['..hhhhh..', '.hHHhhhh.', 'hHhhhhhhh', 'hfffffffh', 'ffffffffg', 'ffffffffg', 'ffffffffg', '.ffffffg.', '..ffffg..'],
            eyes=((2, 4), (2, 5), (6, 4), (6, 5)), shift=1,
            moods={'smile': ((3, 7, 'm'), (4, 7, 'm'), (5, 7, 'm')), 'oh': ((4, 7, 'm'), (4, 8, 'm'), (5, 7, 'm'), (5, 8, 'm')),
                   'cheer': ((3, 7, 'w'), (4, 7, 'w'), (5, 7, 'w'), (4, 8, 'm')), 'shrug': ((4, 7, 'm'), (5, 7, 'm'))}),
    2: dict(wide=7, rows=['..hhh..', '.hHhhh.', 'hhhhhhh', 'fffffff', 'ffffffg', 'ffffffg', '.ffffg.'],
            eyes=((2, 3), (2, 4), (4, 3), (4, 4)), shift=1,
            moods={'smile': ((3, 6, 'm'),), 'oh': ((3, 6, 'm'),), 'cheer': ((3, 6, 'w'),), 'shrug': ((3, 6, 'm'),)}),
    1: dict(wide=5, rows=['.hhh.', 'hhhhh', 'fffff', '.ffg.'], eyes=((1, 2), (3, 2)), shift=0, moods={}),
}


def size_of(long):
    """Which of the three drawings of a driver goes with a boat `long` px long."""
    return 3 if long >= 22 else 2 if long >= 15 else 1


def hat(size, tilt=0):
    """The straw hat, round its middle at the foot of the brim."""
    rows = {3: ['....aabbb....', '...aabbbbc...', '...rrrrrrr...', 'aaabbbbbbbbcc', '.aabbbbbbcc.'], 2: ['...aab...', '..rrrrr..', 'aabbbbbcc'], 1: ['.aab.', 'abbbc']}[size]
    w = len(rows[0])
    px = sprite(rows, {'a': STRAW[0], 'b': STRAW[1], 'c': STRAW[2], 'r': '#E05A4C'})
    return {(x - w // 2, y - len(rows) + 1 + round(tilt * (x - w // 2) / 4)): c for (x, y), c in px.items()}


def tumbling(turn):
    """The straw hat in the air, turned `turn` degrees, round its middle, outlined."""
    sn, cs = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    d = {}
    for y in range(-6, 7):
        for x in range(-6, 7):
            u, v = x * cs + y * sn, x * sn - y * cs + 1.2
            if abs(u) <= 5 and -0.8 <= v <= 0.5:
                d[(x, y)] = STRAW[1] if u > -2 else STRAW[0]
            elif abs(u) <= 2.6 and 0.5 < v <= 4:
                d[(x, y)] = '#E05A4C' if v < 1.6 else STRAW[0] if u < 0 else STRAW[1]
    return outlined(d, INK)


BONE = {3: 4.0, 2: 2.9}                           # half an arm at each size, shoulder to elbow and elbow to hand, the same in every pose
HAND = {'cheer': {3: (-3, -7), 2: (-2, -5)}, 'shrug': {3: (-5, -1), 2: (-4, -2)}, 'reach': {3: (-5, -4), 2: (-4, -4)}}     # from the shoulder, for the arm at our left


def bend(size, hand):
    """The elbow of an arm from (0, 0) to `hand`, up at our left: out and below the straight way there."""
    (x, y), bone = hand, BONE[size]
    far = math.hypot(x, y)
    assert far <= 2 * bone, ('out of reach', size, hand)
    out = math.sqrt(bone ** 2 - far ** 2 / 4) / far
    return x / 2 + y * out, y / 2 - x * out


def driver(team, size, pose, look, back, wave, hatted=True):
    """A driver from the waist up, outlined, round (0, 0), the middle of the waist. pose: 'ride', 'cheer', 'shrug',
    'oh' or 'reach'; look: -1, 0, 1, the way the face is turned; back: seen from behind; wave: the scarf's pose."""
    t, g = TEAMS[team], HEADS[size]
    pal = {'h': t['hair'][0], 'H': t['hair'][1], 'f': t['skin'][0], 'g': t['skin'][1], 'K': '#201838', 'm': '#9C2C40', 'w': '#FFFFFF'}
    wide, rows = g['wide'], g['rows']
    trunk = {3: (7, 5), 2: (5, 3), 1: (3, 2)}[size]
    body, head, arms = {}, {}, {}
    for y in range(trunk[1]):
        for x in range(trunk[0]):
            body[(x - trunk[0] // 2, y - trunk[1] + 1)] = t['vest'][1 if x >= trunk[0] - (2 if size > 1 else 1) else 0]
    if size == 3 and not back:                    # the jacket's fastening
        body[(0, -3)] = body[(0, -2)] = body[(0, -1)] = t['vest'][1]
    hy = -trunk[1] - len(rows) + 1
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                head[(x - wide // 2, hy + y)] = pal['h' if back and ch in 'fg' and y < len(rows) - 1 else ch]
    if not back:
        for x, y in g['eyes']:
            head[(x - wide // 2 + look * g['shift'], hy + y)] = pal['K']
        mood = {'ride': 'smile', 'reach': 'smile'}.get(pose, pose)
        if not (team == 'mint' and mood in ('smile',)):
            for x, y, ch in g['moods'].get(mood, ()):
                head[(x - wide // 2 + (look if size == 3 else 0), hy + y)] = pal[ch]
        if team == 'mint' and size > 1:           # a ginger moustache
            for x in range(-2, 3) if size == 3 else range(-1, 2):
                if size < 3 or x:
                    head[(x + look * (size == 3), hy + (7 if size == 3 and abs(x) > 1 else 6 if size == 3 else 5))] = t['hair'][0]
            if size == 3:
                head[(look, hy + 6)] = t['hair'][0]
    if team == 'coral' and size > 1:              # goggles pushed up into the hair
        y = hy + (2 if size == 3 else 1)
        for x in range(-(wide // 2) + (size == 2), wide // 2 + (size == 3)):
            head[(x, y)] = '#3C4470'
        if not back:
            for x in ((-3, -2, 1, 2) if size == 3 else (-2, 1)):
                head[(x + look, y)] = '#8CE8FF'
                if size == 3:
                    head[(x + look, y - 1)] = '#D8FBFF' if x in (-3, 1) else '#8CE8FF'
    if team == 'purple' and size == 3:            # a round cloud of hair
        for x, y in ((-5, 2), (-5, 3), (-5, 1), (5, 2), (5, 3), (5, 1), (-4, 1), (4, 1), (-3, 0), (3, 0), (-5, 4), (5, 4), (-1, -1), (0, -1), (1, -1), (-2, -1), (2, -1)):
            head[(x, hy + y)] = pal['h']
    sh = -trunk[1] + 1                            # the shoulders' row
    a, b = trunk[0] // 2 + 1, t['skin']

    th = 2 if size == 3 else 1

    def arm(side, elbow, hand):
        """An arm of bare skin from the shoulder; side: -1 at our left, 1 at our right. The hand is wider than the wrist."""
        way = [(0, 0), elbow, hand]
        for (x0, y0), (x1, y1) in zip(way, way[1:]):
            n = max(math.ceil(max(abs(x1 - x0), abs(y1 - y0))), 1)
            for i in range(n + 1):
                x, y = math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5)
                for u in range(th):
                    arms[((-a - th + 1 + x if side < 0 else a - x) + u, sh + 1 + y)] = b[u]
        x = -a - th + 1 + hand[0] if side < 0 else a - hand[0]
        for u in range(th + 1):
            for v in range(2):
                arms[(x + u - (side < 0), sh + 1 + hand[1] - v)] = b[u == th]

    if size > 1:
        wheel = ((-1, 2), (2, 3)) if size == 3 else ((-1, 1), (0, 1))          # the hands on the wheel, behind the cockpit's edge
        for side in (-1, 1):
            if pose in HAND and not (pose == 'reach' and side > 0):
                arm(side, bend(size, HAND[pose][size]), HAND[pose][size])
            else:
                arm(side, *wheel)
    px = outlined({**arms, **body} if back else {**body, **arms}, INK)
    px = {**px, **outlined(head, INK)}
    if team == 'purple':                          # the knot of the scarf; its tail is drawn by boat()
        for x in range(-(trunk[0] // 2), trunk[0] // 2 + 1):
            px[(x, sh - 1 + (size == 1))] = SCARF[0]
            if size == 3:
                px[(x, sh)] = SCARF[1]
    if team == 'mint' and hatted:
        px.update({(x, y + hy + (2 if size > 1 else 1)): c for (x, y), c in outlined(hat(size), INK).items()})
    if team == 'mint' and pose == 'reach':        # the hat by its brim in his hand, the fingers over it
        x0, y0 = -a - th + 1 + HAND['reach'][size][0], sh + 1 + HAND['reach'][size][1]
        px.update({(x0 - 3 + x, y0 - 1 + y): c for (x, y), c in outlined(hat(2, -0.4), INK).items()})
        px.update({(x0 + u, y0 - v): b[u == th - 1] for u in range(th) for v in range(2)})
    return px


def boat(team, long, way, lean=0.0, pose='ride', look=None, wave=0, hatted=True):
    """A boat and its driver, outlined, round the middle of its waterline: {(x, y): colour}."""
    solid = hull(team, long, way, lean)
    size = size_of(long)
    a = math.radians(way)
    h = Hull(long)
    f = -long * 0.17
    d = f * math.cos(a)
    z = h.tall * 0.72
    sx, sy = f * math.sin(a) + lean * z * math.cos(a), d * SIN - z * COS
    back = math.cos(a) < -0.3 and pose not in ('shrug', 'cheer')
    if look is None:
        look = 0 if abs(math.sin(a)) < 0.45 else 1 if math.sin(a) > 0 else -1
    crew = {(round(sx) + x, round(sy) + y): c for (x, y), c in driver(team, size, pose, look, back, wave, hatted).items()}
    out = outlined({p: c for p, (c, _) in solid.items()}, INK)
    front = {p for p, (_, near) in solid.items() if near > d + h.long * 0.10 and p[1] > sy - 1.5}
    if team == 'purple':                          # the scarf streams out behind, over the stern
        tail = {}
        n = round(long * 0.62)
        if pose == 'shrug':                       # at rest it hangs down his chest
            n = 0
            for j in range({3: 6, 2: 4, 1: 2}[size]):
                for i in range(size - 1):
                    crew[(round(sx) + {3: 1, 2: 1, 1: 0}[size] + i, round(sy) - {3: 4, 2: 2, 1: 1}[size] + j)] = SCARF[j > size]
        side = 1 if math.sin(a) < -0.2 and pose != 'oh' else -1
        y0 = round(sy) - {3: 5, 2: 3, 1: 1}[size]
        for i in range(n):
            x = round(sx) + side * ({3: 4, 2: 3, 1: 2}[size] + i)
            yy = y0 - round(0.30 * i + 1.6 * math.sin(i * 0.55 + wave * 2.1) * min(1, i / 4))
            deep = {3: 3, 2: 2, 1: 1}[size]
            for j in range(deep):
                tail[(x, yy + j)] = SCARF[1 if i >= n - 2 or size == 3 and j == 2 else 0]
        out.update(outlined(tail, INK) if size > 1 else tail)
    for p, c in crew.items():
        if p not in front:
            out[p] = c
    return out


# ---- the buoys

def buoy(tall, red, lean=0.0, squash=0.0):
    """A fat inflatable buoy, round the middle of its foot: broad below, its top nearly flat, two broad bands.
    lean: how far its top leans over, in heights."""
    d = {}
    a, b = (('#FF8C7C', '#F03C44', '#B42448'), ('#FFF2A0', '#FFCC30', '#E09020'))[::1 if red else -1]
    foot, top = tall * 0.36 * (1 + squash), tall * 0.24 * (1 + squash)
    for j in range(tall):
        u = (j + 0.5) / tall                      # 0 at the foot
        half = foot + (top - foot) * u
        if u > 0.86:
            half -= tall * 0.07
        mid = lean * tall * u ** 1.3
        for x in range(math.ceil(mid - half - 0.01), math.floor(mid + half + 0.01) + 1):
            v = (x - mid) / max(half, 0.5)
            # the bands sag a little in front, as on anything round
            w = u + 0.07 * (1 - v * v)
            tone = a if w < 0.36 or w > 0.72 else b
            d[(x, -j)] = tone[0 if -0.72 < v < -0.22 and tall > 9 else 2 if v > 0.46 else 1]
    return outlined(d, INK)


# ---- the course

class Plan:
    """Where things are in one version. Places are given as in the art version; on the face the lake starts lower and
    the far boats lower still, clear of the date, so its rows lie closer together."""

    def __init__(self, art):
        self.art = art
        self.shore = 22 if art else 29            # the first row of the lake
        self.size = 1.0 if art else 0.92

    def row(self, y):
        return y if self.art else 59 + (y - 57) * (1 if y > 57 else 0.625)

    def unrow(self, y):
        """The art version's row for one of this version's."""
        return y if self.art else 57 + (y - 59) / (1 if y > 59 else 0.625)

    def long(self, y):
        """How long a boat at row y is."""
        return max(11, min(31, round((11 + (y - 26) * 0.72) * self.size)))


# each boat, for each step of two frames: its place, its heading, its lean, then what its driver does
RACE = {
    'purple': {2: (23, 25, 80, 0, 'ride'), 3: (31, 25, 65, 0, 'ride'), 4: (36, 28, 30, .2, 'ride'), 5: (35, 33, -35, -.2, 'ride'),
               6: (32, 38, -40, -.2, 'ride'), 7: (34, 43, 40, .2, 'oh'), 8: (29, 44, 100, 0, 'oh'), 9: (24, 44, 190, 0, 'oh'),
               10: (21, 44, 280, 0, 'oh'), 11: (20, 44, 370, 0, 'oh'), 12: (19, 44, 460, 0, 'oh'), 13: (19, 44, 180, 0, 'shrug'),
               14: (19, 44, 180, 0, 'shrug'), 15: (19, 44, 180, 0, 'shrug'), 16: (19, 44, 180, 0, 'shrug'),
               17: (19, 45, 180, 0, 'shrug'), 18: (20, 49, 180, 0, 'cheer'), 19: (21, 56, 180, 0, 'cheer'), 20: (22, 66, 180, 0, 'cheer'),
               21: (22, 82, 180, 0, 'cheer')},
    'mint': {3: (23, 25, 80, 0, 'ride'), 4: (30, 25, 70, 0, 'ride'), 5: (36, 27, 40, .2, 'ride'), 6: (37, 31, -25, -.1, 'ride'),
             7: (42, 33, 60, .2, 'ride'), 8: (49, 34, 65, .3, 'oh'), 9: (54, 36, 50, .1, 'oh'), 10: (56, 37, 40, 0, 'oh'),
             11: (55, 38, -40, 0, 'oh'), 12: (55, 39, -50, 0, 'oh'), 13: (55, 40, -50, 0, 'oh'), 14: (55, 42, -50, 0, 'ride'),
             15: (57, 45, -50, -.1, 'reach'), 16: (55, 48, -45, -.1, 'reach'), 17: (49, 53, -45, -.1, 'ride'), 18: (45, 58, -35, 0, 'cheer'),
             19: (42, 68, -30, 0, 'cheer'), 20: (39, 83, -20, 0, 'ride')},
    'coral': {6: (23, 25, 80, 0, 'ride'), 7: (30, 25, 65, 0, 'ride'), 8: (36, 29, 20, .2, 'ride'),
              9: (34, 35, -45, -.2, 'ride'), 10: (31, 40, -30, -.1, 'ride'), 11: (33, 46, 45, .3, 'ride'),
              12: (37, 52, 50, .2, 'ride'), 13: (38, 57, 35, 0, 'cheer'), 14: (37, 58, 20, 0, 'cheer'), 15: (36, 58, -20, 0, 'cheer'),
              16: (34, 62, -35, 0, 'cheer'), 17: (29, 71, -30, 0, 'cheer'), 18: (24, 85, -25, 0, 'ride')},
}
FINISH = 55
BUOYS = [(27, 28, 7, False), (45, 41, 16, True), (3, FINISH, 20, False), (64, FINISH, 16, False)]     # place, height, whether its foot is red
BUMPED = 1
NOD = {7: .30, 8: -.34, 9: .18, 10: -.10, 11: .05}             # how the bumped buoy leans at each step
# the hat in the air (place, and how far it has turned), then the steps for which it sits on the buoy; the face
# keeps it clear of the date
HAT = {True: {8: (51, 15, 50), 9: (48, 13, 120), 10: (45, 18, -25)}, False: {8: (60, 24, 50), 9: (60, 19, 120)}}
HAT_LOST, HAT_OFF = 8, 15
TURN = 11                                         # the coral boat's hard turn, where the spray goes up


def bob(k, phase):
    """A buoy's slow ride on the water: a pixel down and up, over the loop's three swells."""
    return int(math.sin(2 * math.pi * (3 * (k // 2 * 2) / FRAMES + phase)) > 0.3)


# ---- what never moves

def pine(d, x, foot, tall, tone, free):
    """A pine, a tier to every three rows, the sun on its left."""
    for j in range(tall):
        half = (j % 4 * 0.5 + j * 0.24) if tall > 7 else j * 0.42
        for i in range(-int(half), int(half) + 1):
            q = (x + i, foot - tall + 1 + j)
            if free(*q):
                d[q] = tone[0 if i < 0 and j % 4 > 1 else 2 if i > half * 0.4 else 1]


PARASOLS = {2: ['.rwr.', 'rwrwr'], 3: ['..wrw..', '.wwrww.', 'rwwrwwr'], 4: ['...wrw...', '.rwwrwwr.', 'rrwwrwwrr']}


def parasol(d, x, foot, r, tone):
    """A striped beach parasol on its pole, r px to either side, and its shade on the sand."""
    for i in range(0, r + 1):
        d[(x + i, foot)] = '#E0B478'
    rows = PARASOLS[r]
    for j in (0, 1):
        d[(x, foot - j)] = '#A87848'
    for (i, j), c in sprite(rows, {'r': tone, 'w': '#FFFFFF'}).items():
        d[(x - r + i, foot - 1 - len(rows) + j)] = c


def peaks(plan, x):
    """The mountains' outline at column x, and which of the two ranges it is."""
    if plan.art:
        hills = [(13, 10, 0.75), (37, 6, 0.80), (58, 11, 0.70)]
        return min((t + abs(x - c) * s + 0.9 * math.sin(x * 1.7) * (abs(x - c) > 1), c) for c, t, s in hills)
    hills = [(1, 12, 0.95), (63, 15, 0.95), (30, 25, 0.12)]
    return min((t + abs(x - c) * s + 0.5 * math.sin(x * 1.7) * (abs(x - c) > 1), c) for c, t, s in hills)


def coast(plan, x):
    """The first row of water at column x: the beach comes forward on the right."""
    return plan.shore + (0 if x < 38 else round(1 + 8.5 * ((x - 38) / 25) ** 2 * (1 if plan.art else .7)))


def still(plan):
    """Sky, mountains, far shore, beach and water, as they never change."""
    d = {}
    s = plan.shore

    def free(x, y):
        return 0 <= x < N and 0 <= y < N and (plan.art or not near_calm(x, y))
    sky = SKY_ART if plan.art else SKY
    for y in range(N):
        for x in range(N):
            d[(x, y)] = stops_colour(sky, y)
    for x in range(N):                            # the mountains: lit on the left, snow on their heads
        top, c = peaks(plan, x)
        for y in range(math.ceil(top), s + 1):
            if not free(x, y):
                continue
            peak = peaks(plan, c)[0]
            lit = x - c < (y - peak) * 0.25 + 1.2 * math.sin(y * 1.3)
            snow = y - peak < 4.2 + 1.5 * math.sin(x * 2.1) and not (not plan.art and c == 30)
            far = min(1, (y - peak) / 14)
            tone = ('#FFFFFF' if lit else '#C4DCF4') if snow else mix('#92A8DC' if lit else '#7088C4', '#A4D4D8', far * 0.65)
            d[(x, y)] = tone
    for x in range(N):                            # the wooded far shore
        top = s - 3 - 1.2 * math.sin(x * 0.31 + 1) - (x % 3 == 1)
        for y in range(math.ceil(top), s):
            if free(x, y) or y > 24:
                d[(x, y)] = '#3C9C7C' if y <= math.ceil(top) else '#2C8470'
    for y in range(s, N):
        for x in range(N):
            if y >= coast(plan, x):
                d[(x, y)] = water(plan, x, y)
    for x in range(34, N):                        # the beach
        edge = coast(plan, x)
        back = s - 1 if x < 44 else s - 2
        for y in range(back, edge):
            d[(x, y)] = '#FFE9B4' if y < edge - 1 else '#F2D090'
        for j, c in enumerate(('#E4FFF4', '#B4F2E4')):
            d[(x, edge + j)] = c
    drop = 1.0 if plan.art else 0.7
    for x, dy, r, tone in ((38, 0, 2, '#2C9CE0'), (53, 2, 3, '#F4506C'), (60, 6, 4, '#2C9CE0')):
        parasol(d, x, s + round(dy * drop), r, tone)
    return d


def water(plan, x, y):
    """The lake: turquoise by the far shore, deep blue near us, in long soft ripples of close tones."""
    u = (y - plan.shore) * 41 / (63 - plan.shore)
    c = stops_colour(LAKE, round(u / 1.5) * 1.5)
    wide = 7 + u * 0.35
    v = math.sin((x + 9 * math.sin(y * 1.9)) / wide * 2) + 0.6 * math.sin(y * 2.3 + x * 0.05)
    return mix(c, '#FFFFFF', 0.10) if v > 1.0 else mix(c, '#0C5CA8', 0.10) if v < -1.0 else c


GLINTS = [(30, 26, 4), (8, 36, 5), (52, 34, 5), (27, 38, 5), (22, 47, 6), (55, 47, 6), (30, 59, 7), (48, 60, 7), (10, 60, 7), (40, 47, 6)]


def glints(plan, d, k):
    """Bars of sun on the water that stay in their places and come and go slowly."""
    for i, (x, y, w) in enumerate(GLINTS):
        s = math.sin(2 * math.pi * (k // 2 * 2 / FRAMES + i * 0.37))
        s = max(0, round(s * 4) / 4)
        y = round(63 - (63 - y) * (63 - plan.shore) / 41)
        for j in range(w):
            for q, p in (((x + j, y), 1), ((x + j + 2, y + 1), 0.6)):
                if q in d and q[1] >= coast(plan, min(63, max(0, q[0]))) + 2:
                    d[q] = mix(d[q], '#E8FFFC', 0.55 * s * p)


def headland(plan):
    """The wooded point the boats come round, on the left."""
    d = {}
    foot = round(plan.row(27.5))

    def free(x, y):
        return 0 <= x < N and (plan.art or not near_calm(x, y))
    for x in range(0, 23):
        top = foot - 4 + round(5 * (x / 22) ** 3)
        for y in range(top, foot + 1):
            d[(x, y)] = '#78CC6C' if y <= top + 1 else '#48A45C'
        d[(x, foot + 1)] = '#C8A878'
        if x < 21:
            d[(x, foot + 2)] = '#B4F2E4'
    for x, up, tall, t in ((14, 1, 10, 0), (4, 3, 15, 1), (9, 2, 14, 0), (18, 0, 8, 1), (1, 1, 13, 0), (7, 0, 9, 1), (13, -1, 7, 1)):
        if not plan.art:
            tall = round(tall * (0.9 if x < 10 else 0.62))
        pine(d, x, foot - up, tall, (('#48B070', '#2C8C60', '#1C6C58'), ('#3CA068', '#247C5C', '#185C54'))[t], free)
    return d


# ---- wakes, spray and the finish line

def place(plan, team, n):
    """Where a boat is at step n: column, row."""
    r = RACE[team].get(n)
    return r and (r[0], plan.row(r[1]))


WAKE = 6                                          # how many steps a wake lasts


def wakes(plan, d, n):
    """The boats' wakes at step n: a bright band of churned water that widens as it fades, with a paler arm on
    either side of it."""
    best = {}
    for team, track in RACE.items():
        path = [(i, place(plan, team, i)) for i in sorted(track)]
        for (i, a), (j, b) in zip(path, path[1:]):
            now = n + STEPS if n + STEPS - i <= WAKE else n          # a wake may outlast the loop's end
            if j > now or now - i > WAKE:
                continue
            steps = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) * 2))
            for q in range(steps):
                t = q / steps
                cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
                old = now - (i + t)
                if not 0 <= old < WAKE:
                    continue
                big = plan.long(plan.unrow(cy)) / 28
                core, arm = big * (3.4 + 0.4 * old), big * (4.0 + 1.5 * old)
                fade = (1 - old / WAKE) ** 1.3
                r = int(arm + 2)
                for y in range(math.floor(cy - r * 0.7), math.ceil(cy + r * 0.7) + 1):
                    for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
                        if (x, y) not in d or y < coast(plan, min(63, max(0, x))) + 1:
                            continue
                        e = math.hypot(x - cx, (y - cy) / 0.62)
                        s = 0.62 * fade if e < core else 0.26 * fade if e < arm and old < 4 else 0
                        if s > best.get((x, y), 0):
                            best[(x, y)] = s
    for q, s in best.items():
        d[q] = mix(d[q], '#E4FBFA', round(s * 8) / 8)


def spray(plan, d, k, lake):
    """The sheet of water the coral boat throws up on the outside of its turn: it grows over three frames and sinks over
    five, and a few drops fly from its edge, over open water only (lake: the picture before the boats are drawn)."""
    i = k - TURN * 2
    if not 0 <= i < 8:
        return
    x0, y0 = place(plan, 'coral', TURN)
    x0, y0 = x0 - 5, y0 + 4
    size, root, pale = ((8, 0, 0), (13, 0, 0), (17, 0, 0), (17, 4, 0), (17, 8, 1), (17, 11, 1), (17, 13, 2), (17, 14.5, 2))[i]
    size, root = size * plan.size, root * plan.size
    for y in range(int(y0 - 20), int(y0 + 4)):
        for x in range(int(x0 - 22), int(x0 + 2)):
            if (x, y) not in d:
                continue
            dx, dy = x0 - x, y0 - y
            r = math.hypot(dx, dy)
            a = math.degrees(math.atan2(dy, dx)) + 1.6 * r       # the rays bow over
            if not -4 < a < 78:
                continue
            ray = math.cos(math.radians((a + 4) * 360 / 20.5))
            if root <= r < size * (0.86 - 0.14 * ray):
                tone = FOAM[min(2, pale + (ray > 0.35 and r > 4) + (r > size * 0.8))]
                d[(x, y)] = mix(d[(x, y)], tone, 0.95)
    for n, (dx, up) in enumerate(((-19, 9), (-15, 14), (-9, 17), (-20, 3))):       # each drop falls once, two pixels long
        t = i - 2 - n % 2
        if 0 <= t < 4:
            for e in (0, 1):
                q = (int(x0 + dx - t), int(y0 - up * plan.size + t * t) + e)
                if q in d and q[1] > plan.shore + 2 and d[q] == lake[q]:
                    d[q] = FOAM[0]


def swag(plan, d):
    """The floating finish line: a string of pennants between the two nearest buoys, which dips to the water."""
    y = round(plan.row(FINISH))
    a, b = 9, 58
    colours = ('#FF5C6C', '#FFD83C', '#FFFFFF', '#5CE0A8')
    for x in range(a, b + 1):
        u = (x - a) / (b - a)
        top = round(y - 11 + 11 * (1 - abs(2 * u - 1) ** 3))
        d[(x, top)] = '#FFF8EC'
        i, part = divmod(x - a - 2, 6)
        if part < 5 and i < 8 and x > a + 1:
            for j in range(1, (2, 3, 5, 3, 2)[part]):
                d[(x, top + j)] = colours[i % 4]


# ---- a frame

def put(d, px, x, y):
    """Set a sprite down on the picture."""
    for (i, j), c in px.items():
        q = (x + i, y + j)
        if q in d:
            d[q] = c


def afloat(d, x, y, half, deep, strong=0.8):
    """The foam round the foot of something that floats."""
    for j in range(-2, deep + 2):
        for i in range(-half - 2, half + 3):
            e = math.hypot(i / (half + 1.6), j / (deep + 0.8))
            q = (x + i, y + j)
            if e <= 1 and q in d:
                d[q] = mix(d[q], '#F4FFFE', strong if e < 0.86 else strong * 0.5)


def compose(plan, k, back, point):
    """Frame k."""
    d = dict(back)
    n = k // 2
    glints(plan, d, k)
    wakes(plan, d, n)
    lake = dict(d)
    things = [(plan.row(27.5), lambda: put(d, point, 0, 0))]
    for i, (x, y, tall, red) in enumerate(BUOYS):
        def draw(i=i, x=x, y=y, tall=tall, red=red):
            foot = round(plan.row(y)) + bob(k, i * 0.29)
            tall = round(tall * (1 if plan.art else 0.92))
            lean = NOD.get(n, 0) if i == BUMPED else 0
            afloat(d, x, foot + 1, round(tall * 0.36), 1 + tall // 12, 0.5)
            put(d, buoy(tall, red, lean), x, foot)
            if i == BUMPED and max(HAT[plan.art]) < n < HAT_OFF:
                put(d, outlined(hat(2, 0.4), INK), x, foot - tall)
        things.append((plan.row(y), draw))
    for team, track in RACE.items():
        if n not in track:
            continue
        x, y, way, lean, pose = track[n]

        def draw(team=team, x=x, y=y, way=way, lean=lean, pose=pose):
            long = plan.long(y)
            a = math.radians(way)
            yy = round(plan.row(y))
            for q in range(-4, 5):                # the water breaks along its whole length
                f = q / 4 * long * 0.46
                afloat(d, round(x + f * math.sin(a)), round(yy + f * math.cos(a) * SIN) + 1, round(long * 0.20), round(long * 0.10), 0.85)
            hatted = team != 'mint' or n < HAT_LOST or n >= HAT_OFF + 2
            put(d, boat(team, long, way, lean, {'smile': 'ride'}.get(pose, pose), None, n, hatted), x, yy)
        things.append((plan.row(y), draw))
    things.append((plan.row(43.9), lambda: swag(plan, d)))        # every boat near the line is in front of it
    things.append((plan.row(45.5), lambda: spray(plan, d, k, lake)))
    for _, draw in sorted(things, key=lambda t: t[0]):
        draw()
    if n in HAT[plan.art]:
        x, y, turn = HAT[plan.art][n]
        put(d, tumbling(turn), x, y)
    if plan.art:
        d.update(label(n))
    return d


def label(n):
    """The score line of the art version: the coral boat's place in the race."""
    place_ = '3RD' if 3 <= n < 13 else '1ST'
    px = {**text('SLALOM', 2, 1, '#FFFFFF'), **text(place_, 62 - gk.text_width(place_), 1, '#FFE45C')}
    d = outlined(px, '#24508C', diagonal=True)
    return {q: c for q, c in d.items() if 0 <= q[1] < N}


KEEP = {INK, PIT, GLASS, *FOAM, *SCARF, *STRAW, '#201838', *(c for t in TEAMS.values() for v in t.values() for c in (v if isinstance(v, tuple) else [v]) if c[0] == '#'),
        *(stops_colour(SKY, y) for y in range(29))}


# The 236 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = [int(v, 16) for v in '1880 5C80 5480 1A51 746A B596 1AA5 7A40 B879 1B39 8540 BE6D 1B3B 7F26 BB89 1C2A 89DC C0E5 1C80 2180 4880 1C80 6C80 5880 1C80 8F46 C3E3 1E80 9480 C680 2080 1880 3880 2080 8880 B080 20BE 998A C74C 228D 9E8D C880 2480 5080 8C80 2480 6880 B080 2480 7C80 5C80 24BD A2BD CA42 268D A69B CC64 28C2 AB80 CD3D 2A80 B080 CE80 2C80 2080 4080 2C80 8480 7080 2C80 8C80 6080 2C80 9C80 E080 2C80 B480 D080 3080 B180 CD80 312B 8268 BC7F 3250 86F4 BF2F 3308 9210 C532 337D 8C95 C247 3414 975F C79D 3480 AC80 9480 3480 BA80 D180 3507 9CD1 CAF6 3786 A3A9 CD49 3797 B676 CEA6 3C44 AEB9 D0EC 3C80 3080 5880 3C80 4280 6880 3C80 4480 7080 3C80 9C80 7C80 3C80 A080 6880 3C80 C080 D280 3C80 C880 DC80 3DED 8D61 C2B8 4081 B9E5 D388 4580 C680 D380 4680 C180 D080 4706 93B7 C5A7 4880 A480 5C80 4880 B080 7080 48B3 C158 D677 4BB9 995B C88E 4C80 3880 6080 4C80 AE80 E880 4D80 CC80 D480 4D9D A635 CF21 503F 9CF5 CAEA 5069 C67A D5F4 5180 B180 E980 5280 5880 7680 52E2 AEB9 D3C1 5580 D280 D680 5732 BC0E D7F7 5780 B480 E980 58A3 CC62 D79E 5C80 6480 8880 5C80 B680 EA80 5C80 E080 A880 5CA5 CC88 D396 5F85 A40E CDFF 6093 B095 D493 6280 B980 EB80 6480 3880 AC80 65A4 D8EE D8DC 65B7 A946 D0F8 66F2 B93E D8CA 6780 BC80 EB80 684A C7DC DCB5 6C80 E480 B880 6D0D D356 D6CE 6D80 BF80 EC80 7280 C280 EC80 7475 DD4A DC96 74F2 BC8B DB35 756A D1D9 DFAE 7803 B4E3 D6E8 7880 7F80 9580 7880 C580 ED80 7880 CC80 6C80 788C E075 DA95 78D5 94D5 C7F1 7C53 C633 DF5D 7C80 4080 2880 7C80 4880 3080 7D80 C780 EE80 7DDA 9C88 CA2D 7F7C DA72 D7CC 8278 A2F5 CAFC 8380 CA80 EE80 8675 E33C DEEB 876E A9E5 CCF7 87DA BD00 DB9B 8880 9080 A380 8880 CD80 EF80 88D9 C4DD DFA9 8AF2 CD44 E305 8C55 B0BF CEEA 8C80 D080 F280 8C80 DC80 F480 8C80 E880 DC80 8C80 E880 FF80 8D80 D080 F080 8E80 D180 F280 8E80 EB80 CA80 9041 B741 D0C0 9080 D280 F280 9080 F080 CC80 9280 D380 F280 9380 D380 F080 9382 C49E DF86 9433 D11D E58F 9480 6080 E480 9580 AFC9 DB80 9580 D480 F280 9714 B3A9 DB80 9780 D580 F280 9825 E9F9 E15A 9880 D580 F180 98FD B77B DB80 9980 D680 F280 9AC5 E0E7 E87C 9AC6 BC42 DA80 9B80 D780 F280 9C80 2C80 4080 9CF2 C267 DA72 9D80 D880 F380 9E80 D880 F280 A080 D980 F380 A15B EE5B D15B A180 8D80 CF80 A280 DA80 F380 A380 DB80 F280 A480 DB80 F380 A680 DC80 F380 A702 E6B6 EB35 A880 5C80 3480 A880 6880 3C80 A880 7880 4880 A880 DD80 F380 A909 D792 E80E AA80 DE80 F380 AC80 7C80 F480 AC80 DF80 F380 AC80 E480 EE80 AD2C E0A2 EFBF AD80 B580 C280 AF80 E080 F380 B177 DD1A E9FD B180 E180 F380 B380 E280 F380 B47E F280 E477 B480 2480 4880 B480 FA80 D880 B580 E380 F380 B780 E480 F380 B880 E280 DA80 BA80 E580 F380 BC80 E680 F380 BE80 E780 F480 C080 7C80 5480 C080 8A80 3480 C080 E880 F480 C280 E980 F480 C478 DC91 F478 C480 9C80 FC80 C480 EA80 F480 C680 3C80 5080 C680 EB80 F480 C880 5080 3C80 C880 A880 7880 C980 AA80 DB80 C980 EC80 F480 CB80 B480 F880 CC80 5C80 2880 D280 FC80 EA4C D480 DE80 E380 D4E8 EDE5 F4C4 D880 FB80 FF80 DC80 D480 FB80 DD80 F680 F880 E080 5A80 4C80 E080 9080 2080 E080 B480 7880 E085 F4F2 F7D1 E280 A080 7080 E483 FF7A F481 E494 FB70 FF5B E880 A080 2080 E880 A880 8C80 EBB0 B2A3 AE90 F005 FD13 FD30 F080 3C80 4480 F080 7480 2C80 F080 8C80 4480 F280 8F80 9380 F280 C780 5C80 F280 D080 9080 F480 5080 6C80 F480 7C80 4C80 F651 EB51 E9F4 F680 F98F E1CD F69F FDAB FDA2 F780 C980 CE80 F880 6080 4C80 F8B5 F892 F620 FA80 A180 AA80 FA80 E663 8BD5 FF7E F27E A080 FF80 5C80 6C80 FF80 7C80 6480 FF80 8C80 7C80 FF80 9A80 8080 FF80 B080 2C80 FF80 CC80 3080 FF80 D480 B480 FF80 D880 3C80 FF80 E080 6080 FF80 E480 5C80 FF80 E880 F480 FF80 E980 A480 FF80 E980 B480 FF80 F280 E080 FF80 F880 EC80 FF80 FF80 FF80'.split()]
HELD = [HELD[i:i + 3] for i in range(0, len(HELD), 3)]


FITTED_ONLY = [c for c in HELD if '#%02X%02X%02X' % tuple(v // 256 for v in c) not in KEEP]


@functools.lru_cache(None)
def hold(colour):
    """A colour in the nearest of the held ones."""
    if colour in KEEP:
        return colour
    near = min(FITTED_ONLY, key=lambda c: sum((v - h // 256 - (h % 256 - 127.5) / 256) ** 2 for v, h in zip(rgb(colour), c)))
    return '#' + ''.join(f'{h // 256:02X}' for h in near)


def all_frames():
    """Both versions' frames, {art: frames}, fitted to one set of colours."""
    out = {}
    for art in (False, True):
        plan = Plan(art)
        back, point = still(plan), headland(plan)
        out[art] = [compose(plan, k, back, point) for k in range(FRAMES)]
        for k in range(1, FRAMES, 2):             # an odd frame shows no colour that neither frame beside it has
            before, now, after = out[art][k - 1], out[art][k], out[art][(k + 1) % FRAMES]
            now.update({p: after[p] for p, c in now.items() if c not in (before[p], after[p])})
    for f in out[False] + out[True]:
        f.update({p: hold(c) for p, c in f.items()})
    return out


def paint(v):
    """Print the frames: what never changes goes into the backdrop, the rest into one layer."""
    frames = FITTED[v.art]
    moving = [dict() for _ in frames]
    for p in frames[0]:
        cs = [f[p] for f in frames]
        v.back.put(*p, C(cs[0]))
        if len(set(cs)) > 1:
            assert v.art or not (10 <= p[0] <= 54 and p[1] < 28), f'{p} changes beside the clock'
            for k, c in enumerate(cs):
                moving[k][p] = c
    v.anim('race', moving, role='light', lit=False)


# ---- sheets to look at

KEYS = (0, 12, 16, 20, 24, 28, 32, 37)


def sheets():
    """The key moments at 8x, every frame at 3x, and the key moments at 1x and 2x, as the previews show them."""
    folder = os.path.join(DESIGNS, SLUG)
    shown = {}
    for name, path in (('face', 'preview.gif'), ('art', 'art/preview.gif')):
        with Image.open(os.path.join(folder, path)) as gif:
            shown[name] = [f.convert('RGB').resize((N, N), Image.NEAREST) for f in ImageSequence.Iterator(gif)]
        for out, ims, cols, scale in ((f'zoom-moments-{name}.png', [shown[name][k] for k in KEYS], 4, 8),
                                      (f'frames-{name}.png', shown[name], 8, 3)):
            side = N * scale + 4
            page = Image.new('RGB', (cols * side - 4, math.ceil(len(ims) / cols) * side - 4), (24, 24, 24))
            for i, im in enumerate(ims):
                page.paste(im.resize((N * scale, N * scale), Image.NEAREST), (i % cols * side, i // cols * side))
            page.save(os.path.join(folder, out))
    side = 2 * N + 12
    page = Image.new('RGB', (len(KEYS) * side + 12, 2 * (3 * N + 36)), (12, 12, 12))
    for row, name in enumerate(shown):
        for i, k in enumerate(KEYS):
            y = row * (3 * N + 36) + 12
            page.paste(shown[name][k], (12 + i * side, y))
            page.paste(shown[name][k].resize((2 * N, 2 * N), Image.NEAREST), (12 + i * side, y + N + 12))
    page.save(os.path.join(folder, 'panel.png'))


if __name__ == '__main__':
    FITTED = all_frames()
    print('colours:', len({c for art in FITTED for f in FITTED[art] for c in f.values()}))
    _, problems, code = gk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, text=TEXT,
                                 background={"gradient": [SKY[0][1], SKY[-1][1]]})
    sheets()
    low = min(contrast(rgb(t), rgb(stops_colour(SKY, y))) for t in TEXT for y in range(4, 26))
    print(f'text on the sky: {low:.2f}:1 at least')
    if low < MIN_TEXT_CONTRAST:
        problems = list(problems) + [f'text contrast {low:.2f}:1']
    gk.finish(problems, code)
