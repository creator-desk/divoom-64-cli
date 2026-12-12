"""island-windmills: Island Windmills, a design of Summer Postcards with no gallery date.

The picture. Three round, whitewashed windmills with conical thatched caps stand in a row along
a dry golden hill, the nearest tall at the right, the others stepping down to a deep cobalt sea
with pale islands and one small sailing boat. The sun is low at the right, so each wall is
chalk white on that side and soft blue on the other, and each mill's shadow lies long across
the straw. In front runs a low white wall under a burst of magenta bougainvillea, with a grey
cat asleep on it. It is an invented island: no real mill, town or church.

The wheels. Each mill carries twelve thin spokes round a hub, roped together at their tips, and
a triangular canvas sail on every second one. Six sails are sixty degrees apart, so no two are
ever square to each other: at any angle it is a wheel, and never a cross.

The loop, 48 frames at 200 ms (9.6 s). All is still. A breeze comes off the sea as a band of
ripples, then as a wave through the grass; the wheels begin to turn one after another, the
nearest last, and ease to a stop. A few petals drift over the wall. The cat opens an eye, looks
up at the turning sails, stretches and curls up again.

The face. The sky is the clock's ground; the mills stand whole below it. In the art version
the nearest mill rises almost to the top.

Flicker. A wheel turns in poses held for two frames and stops after two sails' spacing (120
degrees), where it looks as it did. The spokes are a thin tone of what is behind them, and only
the canvas is bright. The ripples and the wave in the grass brighten a pixel once a loop.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, stops_colour, vnoise  # noqa: E402

SLUG = 'island-windmills'
META = {"title": "Island Windmills", "category": "nature",
        "description": "Three white windmills on a golden island hill wait above a blue sea until a breeze comes in "
                       "and turns their sails. #windmill #island #pixelart"}

pk.register_ramps({
    'sp_iw_wall':  pk.make_ramp(['#5A74C0', '#8CA6E0', '#B8CBF2', '#EEF0F6', '#FFFDF2']),
    'sp_iw_thatch': pk.make_ramp(['#5A3440', '#94583C', '#CC8C40', '#F2C468', '#FFE8A4']),
    'sp_iw_straw': pk.make_ramp(['#7A5454', '#B47C48', '#E0AC4C', '#F8D070', '#FFECA8']),
})

# Late afternoon: clear blue over a warm haze at the horizon.
SKY = [(0, '#62AAEC'), (12, '#78B8F0'), (22, '#94C8F2'), (28, '#B4D8F0'), (31, '#DCE4DC'), (33, '#FCE4BC'), (63, '#FCE4BC')]

# mills, farthest first: hub (x, y), wheel radius, the tower's middle column, eave and foot rows, its
# half-widths at the eave and the foot, the cap's top row, the haze over it, its turn (first, last frame)
FACE = dict(horizon=33, crest=[(0, 53), (12, 50.5), (26, 50), (40, 48.6), (63, 45)],
            mills=[dict(hub=(6, 42), r=4.8, cx=8.5, eave=41, foot=51, top=2.6, bot=3.4, cap=37, haze=0.10, turn=(8, 32)),
                   dict(hub=(21, 39), r=7.6, cx=25, eave=38, foot=54, top=4.2, bot=5.4, cap=32, haze=0.04, turn=(10, 38)),
                   dict(hub=(48, 39), r=10.8, cx=53.5, eave=39, foot=60, top=6.6, bot=8.4, cap=29, haze=0.0, turn=(13, 45))],
            boat=(31, 38), cat=(27, 53))
ART = dict(horizon=31, crest=[(0, 53), (12, 50.5), (26, 49), (40, 46), (63, 42)],
           mills=[dict(hub=(6, 41), r=5.4, cx=8.5, eave=40, foot=51, top=3.0, bot=3.9, cap=35, haze=0.10, turn=(8, 32)),
                  dict(hub=(20, 33), r=9.0, cx=24.5, eave=32, foot=54, top=5.2, bot=6.6, cap=23, haze=0.04, turn=(10, 38)),
                  dict(hub=(43, 22), r=14.6, cx=50.5, eave=22, foot=60, top=8.6, bot=11.0, cap=5, haze=0.0, turn=(13, 45))],
           boat=(32, 41), cat=(28, 53))
SQUASH = 0.88                                # the wheels face the sea breeze, a little away from us
SS = 6                                       # samples a side, for soft edges
TURN = 120.0                                 # degrees a wheel turns in a loop: two sails' spacing
START = 12.0                                 # where its first spoke rests


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


def along(pts, x):
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if x <= b:
            t = (x - a) / (b - a)
            return p + (q - p) * max(0.0, t)
    return pts[-1][1]


def cover(inside, x, y):
    """How much of the pixel (x, y) is inside a shape, in quarters, so edges stay crisp."""
    hits = sum(inside(x + (i + 0.5) / SS, y + (j + 0.5) / SS) for i in range(SS) for j in range(SS))
    a = hits / (SS * SS)
    return 1.0 if a > 0.55 else 0.5 if a > 0.28 else 0.0


# ---- sky, sea, hill

def sky(x, y, L):
    c = stops_colour(SKY, y + 33 - L['horizon'])
    if L is ART:                             # thin clouds, lit from below
        for (cx, cy, w, h) in ((14, 9, 13, 1.5), (21, 12, 9, 1.2), (4, 17, 8, 1.1)):
            d = abs(x - cx) / w
            if d < 1 and abs(y - cy) < h * (1 - d * d):
                c = mix(c, '#FFF6E4' if y <= cy else '#F4DCD4', 0.85)
    return c


# islands on the horizon: middle column, half-width, height, colour in shade and in light
ISLES = [(3, 9, 4, '#8CA4DC', '#D8C4D4'), (19, 8, 2, '#A4B8E0', '#DCCCD4'), (33, 8, 3, '#86A0DC', '#A8B4E2'),
         (60, 8, 2.4, '#98B0E0', '#DCCCD4')]


def isles(f, L):
    h0 = L['horizon']
    for (cx, w, h, dark, lit) in ISLES:
        for x in range(cx - w, cx + w + 1):
            d = (x - cx) / w
            top = h * (1 - d * d) * (0.72 + 0.5 * noise(x // 2, cx, 4))
            for j in range(1, round(top) + 1):
                put(f, x, h0 - j, lit if x >= cx + 1 + (j % 2) and j >= top - 1.6 - d else dark)


def sea_colour(x, y, L):
    """Cobalt, hazier at the horizon, and turquoise over the sand where the hill meets it."""
    d = y - L['horizon']
    c = stops_colour([(0, '#5C9CE4'), (2, '#2C70D0'), (6, '#1858C0'), (12, '#124CB0'), (20, '#1464BC')], d)
    off = along(L['crest'], x) - y + 2.2 * math.sin(x * 0.35)
    if off < 7:
        c = mix(c, '#22B4CC' if off > 2.6 else '#6CE4D8', 0.75 if off > 2.6 else 0.85)
    elif off < 9:
        c = mix(c, '#1C8CCC', 0.6)
    # long flat patches, as still water lies
    q = vnoise(x * 0.28, y * 1.1, 1.6, 8)
    return mix(c, '#58B4F0', 0.22) if q > 0.66 else mix(c, '#0C3C98', 0.25) if q < 0.3 else c


def ripple(x, y, L):
    """Where the breeze wrinkles the water: short dashes, staggered by row."""
    return noise((x + 3 * (y % 5)) // 3, y, 21) > 0.5 and (y + x // 7) % 2 == 0


def hill(f, L):
    for x in range(N):
        top = along(L['crest'], x)
        for y in range(round(top), N):
            d = y - top
            s = 7.0 - 0.05 * d + 1.5 * (vnoise(x + 0.9 * y, y * 1.7, 5.0, 3) - 0.5)
            # tufts lean in the same way, light on top
            t = noise((x * 2 + y) // 3, y // 2, 6)
            s += 0.9 if t > 0.78 else -1.2 if t < 0.16 else 0
            if d < 1:
                s += 1.2
            c = shade('sp_iw_straw', s)
            if vnoise(x, y * 1.8, 6.0, 31) > 0.78:            # low thyme
                c = mix(c, '#7C9450', 0.7)
            f[(x, y)] = c
    for x in range(27, N):                                    # a terrace of dry stone
        y = round(51.6 - 0.11 * (x - 27) + 0.5 * math.sin(x * 0.5))
        if y > along(L['crest'], x) + 1 and noise(x // 2, 5, 12) > 0.12:
            f[(x, y)] = '#F4E0BC' if noise(x, 3, 12) > 0.4 else '#D8BC98'
            f[(x, y + 1)] = '#A87858'


def shadows(f, L):
    """Each mill's long shadow across the grass, to the left."""
    for m in L['mills']:
        n_ = round(m['r'] * 1.9)
        for i in range(n_):
            x = round(m['cx'] - m['bot']) - i
            w = m['bot'] * 0.30
            y0 = m['foot'] - w * 0.6 + 0.10 * i
            for y in range(round(y0 - w), round(y0 + w * 0.5) + 1):
                if (x, y) in f and y >= along(L['crest'], x):
                    f[(x, y)] = mix(f[(x, y)], '#8C5C88', 0.62 * (1 - 0.45 * i / n_))


# ---- mills

def mill(f, m, L):
    hz = lambda c: mix(c, '#BCD4F0', m['haze'])
    cx, eave, foot, cap = m['cx'], m['eave'], m['foot'], m['cap']
    H = foot - eave

    def half(y):
        t = (y - eave) / H
        return m['top'] + (m['bot'] - m['top']) * t ** 1.2

    def body(x, y):
        if y < eave:
            return False
        h = half(min(y, foot))
        d = (x - cx) / h
        return abs(d) < 1 and y < foot + m['bot'] * 0.16 * math.sqrt(1 - d * d)

    for y in range(int(eave), min(N, int(foot + 4))):
        for x in range(int(cx - m['bot'] - 2), min(N, int(cx + m['bot'] + 3))):
            a = cover(body, x, y)
            if not a or x < 0:
                continue
            d = (x + 0.5 - cx) / half(min(y, foot))
            # chalk white in the sun at the right, blue round to the left
            edge = d - (0.02 + 0.05 * math.sin(y * 0.45))
            s = 9.8 if edge > 0.10 else 7.2 if edge > 0 else 5.2 if edge > -0.14 else 4.1 if d > -0.8 else 3.4
            if d > 0.88:
                s -= 0.9
            if y < eave + max(1.2, H * 0.07):            # under the eave
                s -= 2.6
            if y > foot - 1.5:
                s -= 0.8
            put(f, x, y, mix(f[(x, y)], hz(shade('sp_iw_wall', s)), a))
    over = m['top'] + max(1.0, m['r'] * 0.11)

    def thatch(x, y):
        t = (y - cap) / (eave + 0.6 - cap)
        return 0 <= t < 1 and abs(x - cx) < 0.7 + (over - 0.7) * t ** 0.9 and \
            y < eave + 0.6 - 0.10 * over * ((x - cx) / over) ** 2

    for y in range(int(cap), int(eave) + 2):
        for x in range(int(cx - over - 1), min(N, int(cx + over + 2))):
            a = cover(thatch, x, y)
            if not a or x < 0:
                continue
            w = 0.7 + (over - 0.7) * ((y - cap + 0.5) / (eave + 0.6 - cap)) ** 0.9
            d = (x + 0.5 - cx) / w
            s = 5.0 + 3.2 * d
            ray = math.floor((d + 1) * over * 0.8)       # bundles run down from the top
            s += 0.9 if ray % 2 else -0.5
            if y >= eave - 0.6:
                s -= 1.8
            put(f, x, y, mix(f[(x, y)], hz(shade('sp_iw_thatch', s)), a))
    opening(f, m, hz)


def opening(f, m, hz):
    """A blue door with a round top, and one small pane beside it on the larger mills."""
    cx, foot = m['cx'], m['foot']
    big = m['bot'] > 8
    if m['bot'] < 4.5:
        put(f, round(cx), foot, hz('#2858C4'))
        put(f, round(cx), foot - 1, hz('#3C70DC'))
        return
    w, h = (5, 9) if m['bot'] > 10 else (4, 7) if big else (2, 4)
    x0 = round(cx + m['bot'] * 0.02)
    y0 = round(foot + m['bot'] * 0.12) - h
    for j in range(h):
        for i in range(w):
            if j == 0 and w > 2 and i in (0, w - 1):
                continue
            c = '#1C48B0' if i == 0 else '#2C64D8' if i < w - 1 else '#5090F0'
            put(f, x0 + i, y0 + j, hz(c))
    if big:
        put(f, x0 + 1, y0 + h // 2, '#FFD878')
        wy = round(foot - (foot - m['eave']) * 0.5)      # its one small pane
        for j in range(3):
            put(f, x0 + w, wy + j, '#2C64D8' if j else '#1C48B0')
            put(f, x0 + w + 1, wy + j, '#5090F0' if j else '#1C48B0')
        for i in range(-1, w + 1):                       # the sill, pale stone
            put(f, x0 + i, y0 + h, '#DCC8B4')


def tip(m, deg, d):
    """The point d pixels out along a spoke at `deg`."""
    an = math.radians(deg)
    return m['hub'][0] + SQUASH * d * math.cos(an), m['hub'][1] + d * math.sin(an)


def wheel_shape(m, deg):
    """The wheel at one angle: its spokes and rope as pixels, its canvas as {pixel: (cover, shaded)}."""
    r = m['r']
    spokes, rope, sail = [], [], {}
    for i in range(12):
        a = deg + 30 * i
        rope += pk.line(*tip(m, a, r), *tip(m, a + 30, r))
        spokes += pk.line(*tip(m, a, 1.0), *tip(m, a, r))
    span = 27.0 if r > 8 else 33.0
    inner = (0.34 if r > 8 else 0.30) * r
    reach = r + 0.4
    hx, hy = m['hub'][0] + 0.5, m['hub'][1] + 0.5
    for y in range(int(hy - r - 2), int(hy + r + 3)):
        for x in range(int(hx - r - 2), int(hx + r + 3)):
            a = b = 0
            for i in range(SS):
                for j in range(SS):
                    px, py = (x + (i + 0.5) / SS - hx) / SQUASH, y + (j + 0.5) / SS - hy
                    d = math.hypot(px, py)
                    # canvas: laced along its spoke from a third of the way out, its far corner
                    # hauled towards the next spoke's tip
                    u = (math.degrees(math.atan2(py, px)) - deg) % 60.0
                    if inner < d <= reach and u < span * (d - inner) / (r - inner):
                        a += 1
                        b += u > 0.6 * span * (d - inner) / (r - inner)
            a, b = a / (SS * SS), b / (SS * SS)
            if a > 0.22:
                sail[(x, y)] = (1.0 if a > 0.5 else 0.5, b > 0.5 * a)
    return set(spokes), set(rope) - set(spokes), sail


SHAPES = {}


def wheel(f, m, deg):
    key = (m['hub'], m['r'], round(deg % 60, 3))
    if key not in SHAPES:
        SHAPES[key] = wheel_shape(m, deg)
    spokes, rope, sail = SHAPES[key]
    r = m['r']
    tone = 0.46 if r > 12 else 0.42 if r > 6 else 0.26
    for cells, t in ((spokes, tone), (rope, tone * 0.55 if r > 6 else 0)):
        for q in cells:
            if q in f:                                   # thin: dark on sky and wall, pale on the sea
                low = sum(w * c for w, c in zip((0.3, 0.59, 0.11), pk.rgb(f[q]))) < 132
                f[q] = mix(f[q], '#E8DCC8', t * 0.9) if low and q[0] < m['cx'] - m['top'] else mix(f[q], '#4C3458', t)
    for q, (a, low) in sail.items():
        if q in f:
            c = '#F2CB9C' if low else '#FFF8E0'
            f[q] = mix(f[q], mix(c, '#BCD4F0', m['haze']), a)
    hx, hy = m['hub']
    hub = {(0, 0): '#E8B070', (1, 0): '#A86C48', (0, 1): '#A86C48', (1, 1): '#4A2C40'} if r > 12 else {(0, 0): '#7C4C40'}
    for (i, j), c in hub.items():
        put(f, hx + i, hy + j, c)


def angle_at(k, turn):
    """The wheel's angle at frame k: poses held for two frames, easing in and out."""
    a, b = turn                              # an odd start turns on odd frames, between the others
    t = (a + 2 * ((k - a) // 2) - a) / (b - a)
    return START + TURN * (0.3 * pk.smoothstep(t) + 0.7 * max(0.0, min(1.0, t)))


# ---- the wall, the bougainvillea, the cat

WALL = [(0, 57.0), (20, 57.3), (38, 58.2)]


def wall(f):
    for x in range(0, 38):
        top = round(along(WALL, x))
        for y in range(top, N):
            d = y - top
            s = 9.6 if d == 0 else 8.8 if d == 1 else 5.0 if d == 2 else 5.8 + 1.2 * (vnoise(x, y, 4.0, 14) - 0.5)
            if x == 37:
                s = 9.4 if d else 9.0
            put(f, x, y, shade('sp_iw_wall', s))


BUSH = [(1, 55, 4.4), (6, 53.4, 4.2), (10.5, 56, 3.4), (3.5, 59.5, 4.0), (8.5, 59.4, 3.6), (14, 58.4, 2.2), (6, 57, 3.0)]


def bougainvillea(f):
    for y in range(46, N):
        for x in range(0, 19):
            best = max(1 - math.hypot(x - cx, (y - cy) * 1.1) / r for cx, cy, r in BUSH)
            if best + 0.30 * (noise(x, y, 41) - 0.5) < 0.06:
                continue
            lit = max((cx - x) * -0.10 + (cy - y) * 0.16 for cx, cy, r in BUSH
                      if 1 - math.hypot(x - cx, (y - cy) * 1.1) / r > best - 0.12)
            q = lit + 0.7 * (vnoise(x, y, 2.0, 17) - 0.5)
            c = '#FF74C0' if q > 0.36 else '#F02C9C' if q > -0.02 else '#C4147C' if q > -0.34 else '#861060'
            if noise(x // 2, y // 2, 19) > 0.86:
                c = '#2C7C54' if q < 0.2 else '#58A85C'
            put(f, x, y, c)


CATS = {
    'sleep': ["........", ".lll....", "lggga..a", "lggggggg", "ttggemme"],
    'peek':  ["........", ".lll....", "lggga..a", "lggggggg", "ttggymme"],
    'look':  ["....a..a", "....gggg", ".lllyggy", "lggggmmg", "ttgggggg"],
    'bow':   ["t.......", "tlll....", ".lgga..a", ".ggggggg", ".gg.emme"],
}
INK = {'l': '#A49CC0', 'g': '#5C5478', 'a': '#4A4064', 't': '#4A4064', 'w': '#FFF4EC', 'm': '#C0B4CC', 'y': '#FFE04C', 'e': '#342A4C'}


def cat(f, k, L):
    pose = 'sleep'
    for (a, b, p) in ((19, 22, 'peek'), (22, 33, 'look'), (33, 38, 'bow'), (38, 41, 'peek')):
        if a <= k < b:
            pose = p
    pk.sprite(f, *L['cat'], CATS[pose], INK)


# petals: first frame, starting place, pixels right and down a frame, frames in the air, their colour
PETALS = [(13, 14, 55, 0.95, 0.42, 17, '#F02C9C'), (17, 12, 50, 1.1, -0.1, 15, '#FF74C0'),
          (24, 13, 54, 0.8, 0.55, 15, '#F02C9C')]


def petals(f, k):
    for (k0, x0, y0, vx, vy, life, c) in PETALS:
        t = k - k0
        if 0 <= t < life:
            put(f, round(x0 + vx * t), round(y0 + vy * t + 0.8 * math.sin(t * 0.7)), c)


def boat(f, L):
    x, y = L['boat']
    pk.sprite(f, x, y - 4, ["..w..", "..wc.", ".wwcc", ".wwcc", "bbbbb"], {'w': '#FFFDF2', 'c': '#F4D8B0', 'b': '#E8E0E4'})
    for i in (1, 2, 3):
        put(f, x + i, y + 1, mix(f[(x + i, y + 1)], '#DCE8F8', 0.45))


# ---- the frames

def base(art):
    L = ART if art else FACE
    f = {(x, y): sky(x, y, L) for y in range(N) for x in range(N)}
    isles(f, L)
    for y in range(L['horizon'], N):
        for x in range(N):
            f[(x, y)] = sea_colour(x, y, L)
    hill(f, L)
    shadows(f, L)
    return f


BASE = {}


def frame(k, art):
    L = ART if art else FACE
    if art not in BASE:
        BASE[art] = base(art)
    f = dict(BASE[art])
    h0 = L['horizon']
    for (x, y) in list(f):
        if y < h0:
            continue
        top = round(along(L['crest'], x))
        if y < top:                                      # the breeze on the water, coming in
            if ripple(x, y, L):
                at = 3 + 0.5 * (y - h0) + 0.05 * x
                f[(x, y)] = mix(f[(x, y)], '#C4ECFA', 0.62 * pk.bump((k - at) / 48, 9 / 48))
        else:                                            # and through the grass
            at = 8 + x / 5.0 + 0.25 * (y - top)
            f[(x, y)] = mix(f[(x, y)], '#FFF4C0', 0.55 * pk.bump((k - at) / 48, 9 / 48))
    boat(f, L)
    for m in L['mills']:
        mill(f, m, L)
        wheel(f, m, angle_at(k, m['turn']))
    wall(f)
    cat(f, k, L)
    bougainvillea(f)
    petals(f, k)
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'hill')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, skies={'afternoon': SKY})
    pk.review(SLUG, keys=(0, 14, 26, 36))
    pk.finish(problems, code)
