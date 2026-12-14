"""causeway-fog: The Causeway, the last design of the Louisiana series.

The picture. An early morning of fog on Lake Pontchartrain, seen from just above the water near the causeway's south
end, a little to one side of it. The twin spans, two long, low, flat concrete decks on endless rows of pilings, come in
from the left-hand edge and run straight out across the lake, getting smaller and paler, until they melt into a soft
wall of fog low on the right. The lake is huge, flat and glassy, lilac-pearl grey with a faint gold where the sun
glows through the fog low over the water; it holds soft reflections of the pilings. In front of the bridge stand a
few old weathered timber pilings, free of any deck, at unlike heights; brown pelicans rest on three of them, one to a
post, seen whole and small. No sign, toll booth, light pole, name or lettering.

Something alive. A car's headlights, small, soft and warm, come out of the fog far along the farther deck, grow a
little as they come nearer and pass out of the picture at the near end. The nearest pelican, on the right, stretches
its wings, flaps once and settles; the middle one, its bill held a little forward, tucks its bill along its back and
later lifts it again; the left one shakes its head. The fog thickens over the far spans and thins again. A fish rises
and a ring spreads on the water.

The story, once a loop (48 frames at 200 ms), in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the bridge fading into the fog, the pelicans resting. Poses 2-16
the headlights come along the farther deck and leave on the left; 7-15 the right pelican stretches, flaps and
settles; 16-26 the middle one rests with its bill tucked; 19-22 the left one shakes its head; 10-28 the fog
thickens over the far spans and thins; 22-27 a fish ring spreads. Then everything is as at frame 0.

How it is drawn. The bridge is drawn in one-point perspective from an eye about two metres above the water: each
span is a deck face (a lit parapet edge, the face, a shaded girder line) over its bents, one pile each, every pixel's
depth known, and everything is mixed toward the fog by its depth (`fog_alpha`), so the spans fade without an edge.
The farther span sits below the nearer, seen between its pilings, paler for its distance. The pilings stand only
under the solid deck: no upright crosses a rail, and nothing stands above the deck. The water mirrors the spans and
the old posts, each about its own waterline, softened and mixed toward the lake's own ramp, with faint level
ripples. The pelicans are fixed hand-drawn profile sprites (`PELICAN`), never rotated, at whole pixels: a long low
body, a short neck, a small pale head and a very long bill; their stretch opens both wings in a wide V, never level. The headlights are a
soft warm bar whose width grows with nearness, amber far off and warm white near, shining through the far pilings
where those are lost in the fog. The scene is drawn with the near end on the right and shown mirrored; the
pelicans are laid on the mirrored picture, facing left.

The face. The clock and the date sit on the still lilac-pearl fog in the series' ink navy and deep plum. The bridge
stays below row 26 between x 10 and 54 (its near end rises a little higher in the left-hand column), and everything
that moves stays below row 28 there. The art version also shows the sun as a pale disc through the fog.

Ramps: the series' la_ ramps (from french_quarter_rain.py), and this design's la_causeway_ ramps: fog, water,
concrete, timber, and the pelicans' feathers and heads.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'causeway-fog'
FRAMES, SPEED = 48, 200
META = {"title": "The Causeway", "category": "nature",
        "description": "The long causeway runs out across Lake Pontchartrain and disappears into the morning fog, "
                       "brown pelicans resting on old pilings in front of it. #louisiana #fog #pixelart"}
# the series' ink navy clock and deep plum date, on the pale fog
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared, from french_quarter_rain.py)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- this design's

pk.register_ramps({
    # the fog: lilac-grey in its depth, pearl, a warm cream where the low sun is in it
    'la_causeway_fog': pk.make_ramp(['#8A86A0', '#ABA6BA', '#C9C2CC', '#E0D8D6', '#EFE6DC', '#FAF2E4']),
    # the lake: glassy, pearl near the fog, a soft slate-lilac toward the viewer
    'la_causeway_water': pk.make_ramp(['#3E4258', '#5E6278', '#82849A', '#A8A6B6', '#C8C2C8', '#E4DCD6',
                                       '#F6EEE2']),
    # the bridge's weathered concrete: deep violet shade to a pale lit edge
    'la_causeway_concrete': pk.make_ramp(['#24222E', '#3C3846', '#5A5460', '#7E7680', '#A49A9E', '#CCC2BE']),
    # the old timber pilings: dark wet wood to the silver of a weathered top
    'la_causeway_timber': pk.make_ramp(['#1C1618', '#30262A', '#4A3E3E', '#6A5C56', '#948676', '#C2B8A6']),
    # the pelicans: grey-brown body to the silver of the back
    'la_causeway_pelican': pk.make_ramp(['#221C20', '#3C3236', '#5C4E4C', '#80716A', '#A89A8C', '#D0C6B6']),
    # the pelicans' heads: cream-white with a yellow crown
    'la_causeway_head': pk.make_ramp(['#7A6E62', '#ADA08A', '#D8CCAE', '#F2E8CC', '#FFF8E6']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def mix_np(a, b, t):
    return a + (b - a) * t


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def zone(x, y, art):
    """True where nothing may change on the face: x 10-54 above row 28."""
    return (not art) and 10 <= x <= 54 and y <= 27


class Layer:
    """Colour and coverage, so a thing can be laid over others and mirrored."""

    def __init__(self):
        self.c = np.zeros((N, N, 3))
        self.a = np.zeros((N, N))

    def put(self, x, y, c, a=1.0):
        if not (0 <= x < N and 0 <= y < N) or a <= 0:
            return
        a = min(1.0, a)
        c = c if isinstance(c, np.ndarray) else col(c)
        if self.a[y, x] <= 0:
            self.c[y, x] = c
        else:
            self.c[y, x] = self.c[y, x] + (c - self.c[y, x]) * a
        self.a[y, x] = a + self.a[y, x] * (1 - a)

    def over(self, im):
        im += (self.c - im) * self.a[..., None]


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((c if isinstance(c, np.ndarray) else col(c)) - im[y, x]) * min(1.0, a)


# ---- the view: one-point perspective from an eye EYE metres above the water

H = 35.0              # the horizon's row (lost in the fog)
CX = 6.0              # the vanishing point's column
EYE = 2.0             # the eye above the water, metres
DECK_TOP, DECK_BOT = 5.2, 4.0       # the deck's parapet top and its girders' foot, metres above the water
NEAR_X, FAR_X = 17.0, 40.0          # each span's face across from the eye, metres
DX_END = N - 1 - CX                 # the near end's column offset: depth 1 there for the near span
BENT_Q = 0.3                        # how fast the bents close up: bent i stands at depth 1 + i * BENT_Q (near span)
GLOW = (21.0, 31.0)                 # where the sun glows through the fog, low over the water


def row_at(dx, height, X):
    """The row at column offset dx (from the vanishing point) of something `height` metres above the water on a
    line X metres across from the eye."""
    return H - (height - EYE) * dx / X


def depth(dx, X):
    """How far off a point is, 1 at the near span's near end, at column offset dx on a line X metres across."""
    return DX_END * X / NEAR_X / max(dx, 0.01)


# ---- the fog

def fog_alpha(D, thick=0.0):
    """How far the fog hides something at depth D: nothing at the near end, almost all of it by depth ~7. `thick`
    (0..1) thickens it over the far spans only, leaving the nearer bridge as it is."""
    base = 1.0 - math.exp(-max(0.0, (D - 1.0) / 2.6) ** 1.25)
    extra = 0.45 * thick * smoothstep((D - 2.2) / 2.0) * (1.0 - base)
    return min(1.0, base + extra)


def fog_thick(b):
    """The fog's breath over the far spans: thickening from pose 10, thickest about 19, thin again by 28."""
    return pk.hold(b, BEATS, (10, 18), (21, 28))


# ---- the fog sky and the lake

_SKY = {}


def sky(x, y, art):
    key = (x, y, art)
    if key not in _SKY:
        _SKY[key] = _sky(x, y, art)
    return _SKY[key]


def _sky(x, y, art):
    """The fog: a soft lilac-pearl overhead, paling and warming toward the horizon, warmest where the low sun glows
    through it. Soft large-scale banks so it is not a flat gradient."""
    t = smoothstep(y / H)
    c = mix_np(ramp('la_causeway_fog', 3.4), ramp('la_causeway_fog', 6.8), t)
    bank = vnoise(x * 0.35, y * 1.3, 9.0, 11) - 0.5
    c = c + (ramp('la_causeway_fog', 7.6) - c) * max(0.0, bank) * 0.35 * (0.4 + 0.6 * t)
    gx, gy = GLOW
    d = math.hypot((x + 0.5 - gx) * 0.6, (y + 0.5 - gy) * 1.4)
    g = max(0.0, 1 - d / 16.0) ** 1.6
    c = c + (mix_np(ramp('la_gold', 8.6), ramp('la_causeway_fog', 10), 0.35) - c) * 0.6 * g
    if art:
        # the sun itself, a pale disc in the fog, its edge soft
        sd = math.hypot(x + 0.5 - gx, (y + 0.5 - (gy - 9.0)) * 1.0)
        s = smoothstep((3.6 - sd) / 1.2)
        c = c + (ramp('la_gold', 9.6) - c) * 0.55 * s
    return c


def water_base(x, y):
    """The lake's own colour: pearl where it meets the fog, a soft slate-lilac toward the viewer, the sun's gold in
    a soft column under the glow, and faint level ripples."""
    t = (y - H) / (N - H)
    c = ramp('la_causeway_water', 7.4 - 2.0 * smoothstep(t * 2.2) - 2.0 * smoothstep(t * 1.1))
    gx = GLOW[0]
    w = 7.0 + 8.0 * t
    g = math.exp(-((x + 0.5 - gx) / w) ** 2) * (1 - 0.8 * t)
    c = c + (mix_np(ramp('la_gold', 8.0), ramp('la_causeway_water', 9.5), 0.4) - c) * 0.32 * g
    # faint level ripples: long thin lines a touch lighter, others a touch darker
    r = vnoise(x * 0.12, y * 2.2, 3.0, 21) - 0.5
    c = c + (ramp('la_causeway_water', 9.6) - c) * max(0.0, r) * 0.5 * smoothstep(t * 3)
    c = c + (ramp('la_causeway_water', 3.0) - c) * max(0.0, -r) * 0.16 * smoothstep(t * 3)
    return c


# ---- the twin spans

def span(X, thick, art, car=None):
    """One span on the line X metres across: its deck's face and its bents, mixed toward the fog by depth. Returns
    (layer, waterline(x)) for the reflections."""
    L = Layer()
    fogc = lambda x, y: sky(x, y, art) if y < H else water_base(x, min(N - 1, int(H) + 1))
    for x in range(N):
        dx = x + 0.5 - CX
        if dx <= 0.6:
            continue
        D = depth(dx, X)
        fa = fog_alpha(D, thick)
        top, bot = row_at(dx, DECK_TOP, X), row_at(dx, DECK_BOT, X)
        for y in range(int(math.floor(top)), int(math.ceil(bot))):
            cov = min(y + 1, bot) - max(y, top)
            if cov <= 0:
                continue
            # the parapet's lit top edge, the face, the girders' shaded foot
            u = (y + 0.5 - top) / max(0.8, bot - top)
            st = 4.6 if u < 0.28 else (3.0 if u < 0.78 else 1.8)
            if bot - top < 1.6:
                st = 3.2
            c = ramp('la_causeway_concrete', st + 0.4 * (vnoise(x, y, 3.0, 5) - 0.5))
            c = mix_np(c, fogc(x, y), fa)
            L.put(x, y, c, cov)
    # the bents: one pile each, under the deck, at depths 1, 1 + q, 1 + 2q ... (near span's own spacing)
    wl = lambda x: row_at(x + 0.5 - CX, 0.0, X)
    i = -1
    while True:
        i += 1
        Dn = 0.97 + i * BENT_Q                        # depth of bent i, near span's measure
        D = Dn * X / NEAR_X * (NEAR_X / X)            # the far span's bents stand at the same distances along
        dxc = DX_END * X / NEAR_X / D
        cxp = CX + dxc
        if cxp < CX + 3.0:
            break
        if cxp > N + 3:
            continue
        w = max(0.7, 0.62 * dxc / X)                  # a pile about 0.6 m thick
        fa = fog_alpha(depth(dxc, X), thick)
        top, foot = row_at(dxc, DECK_BOT, X), row_at(dxc, 0.0, X)
        for x in range(int(math.floor(cxp - w / 2)), int(math.ceil(cxp + w / 2))):
            cov_x = min(x + 1, cxp + w / 2) - max(x, cxp - w / 2)
            if cov_x <= 0 or not 0 <= x < N:
                continue
            side = (x + 0.5 - (cxp - w / 2)) / w            # 0 at its left (lit) edge, 1 at its right
            for y in range(int(math.floor(top)), int(math.ceil(foot))):
                cov = min(y + 1, foot) - max(y, top)
                if cov <= 0:
                    continue
                st = 2.3 - 1.0 * side + 0.6 * smoothstep((y - top) / max(1.0, foot - top))
                c = ramp('la_causeway_concrete', st)
                c = mix_np(c, fogc(x, y), fa)
                L.put(x, y, c, cov * cov_x)
    return L, wl


# ---- the old pilings in front, and the pelicans on them

# each post: its centre column, its top row, its foot row (the waterline), its width, and a seed for its weathering
POSTS = [
    (11.0, 53.0, 66.0, 3.6, 1),
    (29.0, 47.4, 59.4, 2.8, 2),
    (46.6, 50.2, 63.0, 3.2, 3),
]


def posts(art):
    L = Layer()
    for (cxp, top, foot, w, seed) in POSTS:
        x0, x1 = cxp - w / 2, cxp + w / 2
        for x in range(int(math.floor(x0)), int(math.ceil(x1))):
            cov_x = min(x + 1, x1) - max(x, x0)
            if cov_x <= 0:
                continue
            side = (x + 0.5 - x0) / w
            for y in range(int(math.floor(top)), int(math.ceil(foot))):
                cov = min(y + 1, foot) - max(y, top)
                if cov <= 0:
                    continue
                st = 3.6 - 2.4 * side + 0.9 * (vnoise(x * 3.0, y * 0.4, 2.0, seed) - 0.5)
                if y < top + 1.0:
                    st = 8.2 - 2.0 * side          # the weathered silver top
                st -= 0.8 * smoothstep((y - foot + 4) / 4)     # wet and dark near the water
                c = ramp('la_causeway_timber', st)
                D = 0.3 + 3.6 / max(w, 0.8) * 0.25
                c = mix_np(c, water_base(x, int(H) + 1), fog_alpha(D))
                L.put(x, y, c, cov * cov_x)
    return L


def post_wl(x):
    for (cxp, top, foot, w, seed) in POSTS:
        if cxp - w / 2 - 1 <= x <= cxp + w / 2 + 1:
            return foot
    return None


# A perched brown pelican in profile, facing left as shown: a long, low, boat-shaped grey-brown body with the wings
# folded along it and paler streaks on the back; a short thick neck rising from the front of the body with a chestnut
# stripe down its back; a small cream head with a faint yellow crown; and a very long straight bill held forward and a
# little down, pale grey-yellow, with the dark pouch a thin line under it. Each pose is rows of letters, the body
# always at columns 7-17 with its middle (column 12) over the post; '.' leaves what is behind. Poses: rest; tuck (the
# bill laid back along the body); lift and turned (a head-shake: the bill raised level, then the head turned toward
# us with the bill seen short); half and open (the stretch: both wings opening outward and up from the body's sides,
# broad, with dark trailing edges, a wide V over the post, never level, so wings and post never make a cross).
PELICAN = {
    'rest': [
        '......YY..........',
        '..ggggWWn.........',
        'ggpppp.Wn.........',
        '.......WWnSsSSs...',
        '.......WnSSsSSsSD.',
        '.......BSSSSsSSDDD',
        '........BBSSSSDDDD',
        '.........BBBBBDD..',
        '...........f..f...',
    ],
    'tuck': [
        '..................',
        '..................',
        '......YYgggg......',
        '......WWnSSsgggg..',
        '.......WnSSsSSsSD.',
        '.......BSSSSsSSDDD',
        '........BBSSSSDDDD',
        '.........BBBBBDD..',
        '...........f..f...',
    ],
    'lift': [
        '.....YY...........',
        'gggggWWn..........',
        '.pppp.Wn..........',
        '.......WnSsSSs....',
        '.......WnSSsSSsSD.',
        '.......BSSSSsSSDDD',
        '........BBSSSSDDDD',
        '.........BBBBBDD..',
        '...........f..f...',
    ],
    'turned': [
        '......YY..........',
        '......WWn.........',
        '......gWn.........',
        '......gWWnSsSSs...',
        '.......WnSSsSSsSD.',
        '.......BSSSSsSSDDD',
        '........BBSSSSDDDD',
        '.........BBBBBDD..',
        '...........f..f...',
    ],
    'half': [
        '.....DSs........sSD....',
        '......DSSs....sSSD.....',
        '......YDDSSssSSDD......',
        '..ggggWWn.SSSSs........',
        'ggpppp.WnSSsSSsSD......',
        '.......WBSSSSsSSDDD....',
        '.......BBBSSSSSDDDD....',
        '.........BBBBBDD.......',
        '...........f..f........',
    ],
    'open': [
        '..DD...............DD..',
        '..DSSs...........sSSD..',
        '...DSSSs.......sSSSD...',
        '....DSSSSs...sSSSSD....',
        '.....DDSSSSsSSSSDD.....',
        '.......DSSSSSSSD.......',
        '......YY.SSSSSs........',
        '..ggggWWnSSsSSsSD......',
        'ggpppp.WnSSSSsSSDDD....',
        '.......BBBSSSSSDDDD....',
        '.........BBBBBDD.......',
        '...........f..f........',
    ],
}
PEL_H = {k: len(v) for k, v in PELICAN.items()}


def pelican_legend():
    return {'Y': ramp('la_causeway_head', 2.6) * 0.5 + ramp('la_gold', 7.6) * 0.5,
            'W': ramp('la_causeway_head', 4.0),
            'g': ramp('la_causeway_head', 1.6), 'r': ramp('la_river', 5.0), 'p': ramp('la_causeway_pelican', 0.8),
            'n': ramp('la_river', 2.0), 'S': ramp('la_causeway_pelican', 5.0), 's': ramp('la_causeway_pelican', 7.6),
            'B': ramp('la_causeway_pelican', 3.0),
            'D': ramp('la_causeway_pelican', 1.4), 'f': ramp('la_causeway_pelican', 0.6)}


def pelican(L, pose, x0, foot_row):
    """Lay a pelican, in the shown (mirrored) picture, with its feet on foot_row (the post's top row - 1) and its
    sprite's left column at x0."""
    rows = PELICAN[pose]
    leg = pelican_legend()
    y0 = foot_row - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in leg:
                L.put(x0 + i, y0 + j, leg[ch])


# ---- the story

def near_pose(b):
    """The nearest pelican (on the right once mirrored): rests, half opens its wings (7), stretches them up (8-10), lowers them half (11-12) in its one
    flap, lifts them again (13-14), half (15) and settles (16 on)."""
    return {7: 'half', 8: 'open', 9: 'open', 10: 'open', 11: 'half', 12: 'half', 13: 'open', 14: 'open',
            15: 'half'}.get(b, 'rest')


def mid_pose(b):
    """The middle pelican holds its bill a little forward, and rests with it tucked along its back at poses 16-26."""
    return 'tuck' if 16 <= b <= 26 else 'lift'


def far_pose(b):
    """The farthest pelican (on the left once mirrored) shakes its head: bill out (19, 22), turned toward us (20, 21)."""
    return {19: 'lift', 20: 'turned', 21: 'turned', 22: 'lift'}.get(b, 'rest')


def car_at(b):
    """The car's place on the farther deck at pose b: its column offset from the vanishing point, or None. It comes
    out of the fog at pose 2 and leaves the picture at the near end after pose 16, easing faster as it nears."""
    if not 2 <= b <= 17:
        return None
    t = (b - 2) / 15.0
    return 11.0 + (DX_END + 6.0 - 11.0) * (0.55 * t + 0.45 * t * t)


def headlights(im, b, art, near):
    """The car's lamps: a soft warm bar on the farther deck, wider as it nears, with a faint halo. The nearer span's
    pilings hide it where they are clear; far off, where they are lost in the fog, the lamps shine through."""
    dx = car_at(b)
    if dx is None:
        return
    X = FAR_X
    D = depth(dx, X)
    w = max(1.3, 1.7 * dx / X)                       # the pair of lamps, seen as one soft bar
    y = row_at(dx, 4.5, X) + 0.5                 # low on the deck, below the parapet's top
    x = CX + dx
    fa = fog_alpha(D, 0.0) * 0.3                     # headlamps carry through fog better than concrete
    near_t = smoothstep((dx - 20.0) / 35.0)
    core = ramp('la_lamp', 5.6 + 2.6 * near_t)       # amber far off in the fog, warm white near
    for xi in range(int(math.floor(x - w / 2 - 1)), int(math.ceil(x + w / 2 + 1))):
        cov = max(0.0, min(xi + 1, x + w / 2) - max(xi, x - w / 2))
        halo = max(0.0, 1 - abs(xi + 0.5 - x) / (w / 2 + 1.2))
        for yi in (int(math.floor(y)) - 1, int(math.floor(y))):
            v = cov if yi == int(math.floor(y)) else 0.0
            a = max(v, 0.45 * halo) * (1 - fa)
            if 0 <= xi < N and 0 <= yi < N:
                a *= 1 - near.a[yi, xi] * (1 - fog_alpha(depth(xi + 0.5 - CX, NEAR_X)))
            if not zone(N - 1 - xi, yi, art):
                put(im, xi, yi, core if v > 0 else ramp('la_lamp', 4.6), a)


def fish_ring(im, b):
    """A fish rises: a flat ring spreads on the water at poses 22-27, brighter on its near and far arcs."""
    age = b - 22
    if not 0 <= age <= 5:
        return
    cx, cy = 39.5, 55.5
    rx = 1.2 + 1.5 * age
    ry = rx * 0.32
    a0 = 0.55 * (1 - age / 6.0)
    for y in range(int(cy - ry - 1), int(cy + ry + 2)):
        for x in range(int(cx - rx - 1), int(cx + rx + 2)):
            e = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / max(ry, 0.6))
            ring = max(0.0, 1 - abs(e - 1) * rx / 1.0)
            if ring <= 0:
                continue
            arc = 0.4 + 0.6 * abs((y + 0.5 - cy) / max(ry, 0.6))
            put(im, x, y, ramp('la_causeway_water', 9.6), a0 * ring * min(1.0, arc))


# ---- reflections

def mirror(im, L, wl, strength=0.5, reach=26.0):
    """Lay layer L's reflection on the water below each column's waterline wl(x): softened, fading with distance."""
    for x in range(N):
        w = wl(x)
        if w is None:
            continue
        for y in range(int(math.ceil(w)), N):
            j = y + 0.5 - w
            sy = w - j
            y0 = int(math.floor(sy - 0.5))
            if y0 < 0:
                continue
            t = sy - 0.5 - y0
            a = L.a[y0, x] * (1 - t) + (L.a[min(N - 1, y0 + 1), x] * t)
            if a <= 0.01:
                continue
            c = L.c[y0, x] * (1 - t) + L.c[min(N - 1, y0 + 1), x] * t
            base = im[y, x]
            c = mix_np(c, base, 0.35)
            fade = max(0.0, 1 - j / reach)
            put(im, x, y, c, a * strength * fade)


# ---- a frame

_STATIC = {}


def statics(art):
    if art not in _STATIC:
        back = np.zeros((N, N, 3))
        for y in range(N):
            for x in range(N):
                back[y, x] = sky(x, y, art) if y < H else water_base(x, y)
        _STATIC[art] = dict(back=back, posts=posts(art))
    return _STATIC[art]


def frame_at(b, art):
    S = statics(art)
    im = S['back'].copy()
    th = fog_thick(b)
    far, far_wl = span(FAR_X, th, art)
    near, near_wl = span(NEAR_X, th, art)
    mirror(im, far, far_wl, 0.35)
    far.over(im)
    mirror(im, near, near_wl, 0.5)
    near.over(im)
    headlights(im, b, art, near)
    fish_ring(im, b)
    mirror(im, S['posts'], post_wl, 0.55, 10.0)
    S['posts'].over(im)
    im = im[:, ::-1].copy()          # drawn with the near end on the right, shown with it on the left
    birds = Layer()
    for (pose, (cxp, top, foot, w, seed)) in zip((near_pose(b), mid_pose(b), far_pose(b)), POSTS):
        pelican(birds, pose, int(round(N - cxp)) - 12, int(top) - 1)    # the post's column once mirrored
    birds.over(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame_at(b, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
        if not art:
            moved = np.any(_CACHE[art] != _CACHE[art][0], axis=(0, 3))[:28, 10:55]
            if moved.any():
                ys, xs = np.nonzero(moved)
                print('WARNING: the face changes beside the clock at', list(zip(xs[:8] + 10, ys[:8])))
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'causeway')


def look(keys=(0, 6, 12, 18, 24, 30, 36, 42)):
    """A quick review without building: the listed frames of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        fr = film(art)
        name = 'art' if art else 'face'
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, k in enumerate(keys):
            im.paste(Image.fromarray(fr[k].astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(keys):
            f = Image.fromarray(fr[k].astype('uint8'))
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}.png'))


def face_stops():
    im = film(False)[0]
    return [(y, hexc(im[y, 31])) for y in range(0, 28, 3)]


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'fog': face_stops()})
    pk.finish(problems, code)
