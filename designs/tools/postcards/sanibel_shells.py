"""sanibel-shells: Sanibel Shells, in the Florida series.

The picture. A clear early morning at low tide on the Gulf shore of Sanibel Island, seen from low over the sand. Four
large shells lie close at hand, the subject of the picture: a lightning whelk on its side, cream with brown streaks,
its spire stepped and knobbed and a sliver of apricot lip showing; a coral-pink scallop, its ribs fanning from an
apricot hinge to a scalloped rim; a slim banded tulip in cream and lilac wound with fine brown lines; and a round
lilac moon snail with its low spiral off centre. Between them only a few soft flecks hint at smaller shells. The low
sun stands off the panel to the left: each shell is lit from the upper left and throws a long soft violet-brown shadow
to the right. Behind them the sand shines where the last wave drained, then the thin sheet of the wave, the
turquoise sea, and a blue sky paling through lilac to peach at the horizon. No people, no signs, no lettering.

Something alive. A shallow wave slides up the beach round the shells, trailing a lace of foam, and draws back; the
sand it leaves mirrors the low sky's rose and lilac, then dulls. Three small sandpipers race it: they run ahead of the
water along the beach, stand while it rests, turn, and follow it back, then dip their bills in the wet sand. The wave
rolls one tiny pink coquina a few pixels up the beach and leaves it where it found it.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the shells, the birds feeding, the next wave's crest a
pale line on the sea. It reaches the shore and slides up (COME) while the birds run (RUN_OUT); it rests and draws back
(GO) with the birds after it (RUN_BACK); the sand dulls, and a new crest shows far out (SWELL_IN).

How it is drawn. `_turned` samples each shell as a lit solid in its own frame, turned once to a fixed angle, and cuts
it out with a crisp edge; none of them ever moves. The waterline runs at a slant, so that a small move up the beach
carries its edge far along it: the birds run across while the water comes toward us, and the foam line needs only a
row or so a pose, which keeps it inside the flash limit. `edge` gives the water's row at each column and pose, and
`wetness` how long ago each pixel was under it.

Light and colour are the Florida series': fl_sky and fl_aqua as in manatee_spring.py, and the same clock and date
pair on a sky at or below step 3.1 of fl_sky. This picture adds its own fl_shell_* ramps.

The face. The clock and the date sit on the still blue sky; the horizon is at row 29 and everything that moves lies
below it. The art version raises the horizon to row 12 and brings the shells closer, filling the lower half.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'sanibel-shells'
FRAMES, SPEED = 48, 200
META = {"title": "Sanibel Shells", "category": "nature",
        "description": "Shells lie strewn across Sanibel's beach at low tide as a shallow wave slides in and draws "
                       "back, sandpipers racing it both ways. #florida #seashells #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

# ---- the Florida series' light (as in manatee_spring.py)

pk.register_ramps({
    # the clear morning sky: deep azure overhead, a strong clear blue, paling to a soft aqua-white low down
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    # spring and sea water: sapphire in the deeps, blue, turquoise, pale aqua over sand
    'fl_aqua': pk.make_ramp(['#061E5C', '#0A3888', '#0C5CA8', '#0E86B8', '#14ACC0', '#3ECAC6', '#86E2D4',
                             '#CCF6EA']),
})

# ---- this picture's materials

pk.register_ramps({
    # the beach at low tide: damp brown-rose sand in shade, warm tan, pale apricot cream in the low sun
    'fl_shell_dry': pk.make_ramp(['#3E2A3E', '#624450', '#8C6456', '#B48660', '#D2AA78', '#EACA98']),
    # sand the wave has just left: violet-brown, rose-brown, a warm wet tan
    'fl_shell_wet': pk.make_ramp(['#30244A', '#4A3658', '#6A4E64', '#8C6A70', '#AE8A80']),
    # what the wet sand mirrors, from the low sky's peach to the blue higher up
    'fl_shell_mirror': pk.make_ramp(['#4C6CB4', '#7484C2', '#A292C2', '#D09CB0', '#F0B09C', '#FFD0A8']),
    # the scallop: wine in the grooves, rose, coral pink, a pale pink rim
    'fl_shell_pink': pk.make_ramp(['#6A1F3E', '#A83A54', '#DC6270', '#F58E8C', '#FFBCB0', '#FFE4DA']),
    # apricot: the inside of a whelk's lip, a scallop's bands
    'fl_shell_apricot': pk.make_ramp(['#7A3430', '#B85C40', '#EA9058', '#FFB982', '#FFDAB0', '#FFF0D8']),
    # cream: the whelk's and the tulip's ground
    'fl_shell_cream': pk.make_ramp(['#5C4460', '#927478', '#C8A890', '#EED4AE', '#FFEECF', '#FFFBEE']),
    # lilac: the moon snail
    'fl_shell_lilac': pk.make_ramp(['#3E2C5C', '#64508A', '#9078B0', '#B8A2CC', '#DCCCE2', '#F8F0F6']),
    # warm brown: the whelk's streaks, the tulip's bands
    'fl_shell_brown': pk.make_ramp(['#34182A', '#5A2A30', '#88482F', '#B4703E', '#D89C60']),
    # the sandpipers' backs
    'fl_shell_bird': pk.make_ramp(['#1E1826', '#43343C', '#76594E', '#A88468', '#D8BC98']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop

# ---- noise and arrays


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def sstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def ramp_img(name, steps):
    """A ramp sampled at an array of fractional steps."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    return lerp(r[i], r[i + 1], s - i)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


# ---- the layout of each version

# hz: the horizon's row; shore: the waterline at rest, its row at the left and the right edge; reach: how many rows
# further the wave comes at the left and the right; shells: (kind, centre x, y, size, turn in degrees), back to front;
# birds: (x at rest, x at the far end of the run, row of the feet at rest, at the far end), the leader first
LAY = {
    True: dict(hz=12, shore=(26.0, 19.5), reach=(24.0, 4.0),
               shells=[('whelk', 18.5, 41.5, 37.0, -24), ('scallop', 50.0, 45.0, 11.6, 14),
                       ('tulip', 14.5, 57.0, 25.0, 7), ('snail', 35.5, 54.0, 7.0, 0)],
               birds=[(28, 54, 26, 28), (17, 44, 27, 29), (6, 34, 28, 30)], coquina=(2, 33)),
    False: dict(hz=29, shore=(39.5, 35.0), reach=(16.5, 3.0),
                shells=[('snail', 37.0, 48.5, 5.4, 0), ('whelk', 15.5, 50.5, 28.0, -20),
                        ('scallop', 51.5, 53.5, 9.0, 14), ('tulip', 28.0, 59.0, 21.0, 5)],
                birds=[(30, 54, 40, 41), (19, 44, 41, 42), (8, 34, 42, 43)], coquina=(1, 45)),
}


def sky_stops(art):
    """Top to bottom: clear blue behind the clock and the date, then quickly through pale lilac to the low sun's
    peach at the horizon. The art version, with less sky, pales sooner."""
    if art:
        return [(0, ramp('fl_sky', 1.6)), (4, ramp('fl_sky', 3.0)), (8, '#8E80C6'), (11, '#FFB898'), (63, '#FFD2B0')]
    return [(0, ramp('fl_sky', 1.9)), (10, ramp('fl_sky', 2.5)), (25, ramp('fl_sky', 3.1)), (26, '#5E8CD0'),
            (27, '#BFA8D2'), (28, '#FFCFAE'), (63, '#FFCFAE')]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# ---- the shells: each a solid turned and lit in its own place, then cut out with a crisp edge

LIGHT = np.array([-0.52, -0.60, 0.61])              # the low sun, from the upper left


def _turned(size_x, size_y, turn, fn, ss=4):
    """Paint a shell: fn(u, v) gives (inside, colour, (nx, ny)) in its own frame, and is sampled over a tile turned
    by `turn` degrees. A pixel belongs to the shell when half of it does: no soft edge. fn's colour is called with
    the light on that spot, lit(nx, ny, nz)."""
    th = math.radians(turn)
    ca, sa = math.cos(th), math.sin(th)
    half = int(max(size_x, size_y) / 2 + 3)
    side = 2 * half + 1
    cov = np.zeros((side, side))
    col = np.zeros((side, side, 3))

    def light(nu, nv):
        nz = math.sqrt(max(0.0, 1 - nu * nu - nv * nv))
        n = (nu * ca - nv * sa, nu * sa + nv * ca, nz)
        return max(0.0, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2])
    for j in range(side):
        for i in range(side):
            acc, hit = np.zeros(3), 0
            for q in range(ss):
                for r in range(ss):
                    px, py = i + (r + 0.5) / ss - half - 0.5, j + (q + 0.5) / ss - half - 0.5
                    c = fn(px * ca + py * sa, -px * sa + py * ca, light)
                    if c is not None:
                        acc += arr(c)
                        hit += 1
            if hit * 2 >= ss * ss:
                cov[j, i] = 1.0
                col[j, i] = acc / hit
    return cov, col


def whelk(length):
    """A lightning whelk lying on its side: a short stepped spire with a knobbed shoulder, then one long whorl
    narrowing to the canal, cream with brown streaks running along it, and a sliver of its apricot lip below."""
    L = length

    def width(s):
        if s < 0.30:                                   # the spire: three steps widening to the shoulder
            edges = [(0.0, 0.015, 0.05), (0.07, 0.06, 0.10), (0.16, 0.115, 0.175), (0.30, 0, 0)]
            for (a, w0, w1), (b, _, _) in zip(edges, edges[1:]):
                if s < b:
                    return w0 + (w1 - w0) * ((s - a) / (b - a)) ** 0.7
        u = (s - 0.30) / 0.70
        return 0.255 * (1 - u) ** 1.25 + 0.035 + 0.03 * math.sin(math.pi * u)

    def fn(x, y, light):
        s = x / L + 0.5
        if not 0 <= s <= 1:
            return None
        w = width(s) * L
        knob = 0.0
        t = y / w
        if 0.27 < s < 0.40:                            # the shoulder's knobs stand out a little
            knob = 0.06 * max(0.0, math.cos(math.asin(max(-1, min(1, t))) * 6.0))
        if abs(t) > 1:
            return None
        ang = math.asin(t)
        lit = light(-0.34 if s < 0.36 else 0.16, 0.92 * t)
        # the lip: along the lower side of the long whorl, from below the shoulder to the canal
        if s > 0.42 and t > 0.50 + 0.18 * (1 - smoothstep((s - 0.42) / 0.12)):
            return ramp('fl_shell_apricot', 4.4 + 3.4 * lit + (1.6 if t > 0.84 else 0))
        suture = min(abs(s - 0.02 * t - b) for b in (0.07, 0.16, 0.30)) * L
        base = 0.7 + 7.6 * lit + 18 * knob
        if suture < 0.5 and s < 0.33:
            return ramp('fl_shell_brown', 3.0 + 4.0 * lit)
        if s >= 0.30:
            wig = 0.16 * math.sin(s * 17.0)
            streak = math.cos((ang + wig + 0.2) * 7.0)
            if streak > 0.70 and s < 0.90:
                return ramp('fl_shell_brown', 2.6 + 5.6 * lit)
        elif math.cos((ang + s * 9) * 5.0) > 0.72 and s > 0.08:
            return ramp('fl_shell_brown', 3.4 + 5.2 * lit)
        return ramp('fl_shell_cream', base)
    return fn, L, 0.62 * L


def scallop(r):
    """A scallop, its ribs fanning from the hinge at the bottom to a scalloped rim, coral pink with apricot and
    cream growth bands, two small ears beside the hinge."""
    ribs = 7

    def fn(x, y, light):
        hx, hy = x, 0.92 * r - y                       # from the hinge, up
        phi = math.atan2(hx, hy)
        d = math.hypot(hx, hy)
        # ears
        if -0.05 * r <= hy <= 0.30 * r and abs(hx) < 0.50 * r - 0.35 * max(0.0, hy - 0.16 * r):
            if abs(phi) > 0.80 or d < 0.16 * r:
                return ramp('fl_shell_pink', 5.6 + 3.2 * light(0.5 * math.copysign(1, hx), 0.2))
        if abs(phi) > 1.02:
            return None
        full = 2 * 0.95 * r * math.cos(phi * 0.86) ** 0.8
        rib = math.cos(phi * (ribs - 1) / 2.04 * 2 * math.pi)
        full *= 1 + 0.028 * rib
        if d > full:
            return None
        rho = d / full
        lit = light(0.62 * math.sin(phi) * rho + 0.16 * math.sin(phi * (ribs - 1) / 2.04 * 2 * math.pi),
                    -0.55 * (rho - 0.62))
        s = 1.0 + 6.2 * lit + (1.0 if rib > -0.25 else -2.4) * min(1.0, rho * 3.0)
        near = smoothstep((0.62 - rho) / 0.5)           # apricot at the hinge, coral, a pale rim
        band = 0.8 * math.exp(-((rho - 0.70) / 0.06) ** 2) - 1.3 * smoothstep((rho - 0.82) / 0.14)
        return pk.mix(ramp('fl_shell_pink', s - band), ramp('fl_shell_apricot', s + 0.4), 0.8 * near)
    return fn, 2.2 * r, 2.2 * r


def snail(r):
    """A round moon snail: a smooth lilac whorl, its low spiral wound toward the upper right in warm brown lines,
    the pale cream crown off centre. The crown is pale and the winding shows, so it never reads as an eye."""
    ax, ay = 0.34 * r, -0.36 * r

    def fn(x, y, light):
        ex, ey = x / (1.06 * r), y / (0.97 * r)
        d = math.hypot(ex, ey)
        if d > 1:
            return None
        lit = light(0.95 * ex, 0.95 * ey)
        dx, dy = x - ax, (y - ay) * 1.12
        rr = math.hypot(dx, dy) / r
        th = math.atan2(dy, dx)
        s = 0.7 + 7.4 * lit
        if rr < 0.20:
            return ramp('fl_shell_lilac', 8.6)
        turn = (math.log(rr / 0.20) / math.log(2.5) - th / (2 * math.pi)) % 1.0
        wound = math.log(rr / 0.20) / math.log(2.5) - th / (2 * math.pi)
        if 0.12 < wound < 2.2 and turn < 0.27 - 0.04 * wound:
            return ramp('fl_shell_brown', 4.6 + 4.6 * lit)
        if y > 0.50 * r:
            return ramp('fl_shell_cream', s - 0.6)
        return ramp('fl_shell_lilac', s)
    return fn, 2.3 * r, 2.0 * r


def tulip(length):
    """A banded tulip: a slim smooth spindle, its tall spire in rounded whorls, grey-cream clouded with apricot and
    lilac, with a few fine dark lines wound round it."""
    L = length
    whorls = [0.0, 0.07, 0.15, 0.26, 0.40]

    def width(s):
        if s < 0.40:
            for a, b in zip(whorls, whorls[1:]):
                if s < b:
                    u = (s - a) / (b - a)
                    return (0.025 + 0.36 * a) + (0.30 * (b - a) + 0.018) * math.sin(math.pi * min(1, u * 0.62 + 0.08))
        u = (s - 0.40) / 0.60
        return 0.172 * (1 - u ** 1.7) * (1 + 0.25 * math.sin(math.pi * min(1, u * 2.2)) * (u < 0.45)) + 0.028

    def fn(x, y, light):
        s = x / L + 0.5
        if not 0 <= s <= 1:
            return None
        w = width(s) * L
        t = y / w
        if abs(t) > 1:
            return None
        lit = light(0.0, 0.94 * t)
        slant = s - 0.035 * t - 0.03 * (1 - t * t)      # lines wind round the shell: curved and a little slanted
        step = 0.8 + 7.4 * lit
        for b in (0.50, 0.60, 0.70):
            if abs(slant - b) * L < 0.52:
                return ramp('fl_shell_brown', 1.8 + 4.2 * lit)
        for b in whorls[1:]:
            if abs(slant - b) * L < 0.5:
                return ramp('fl_shell_lilac', 2.2 + 4.4 * lit)
        if float(vn(s * 11, t * 1.6, 1.0, 14)) > 0.60:
            return ramp('fl_shell_lilac', step + 0.8)
        return ramp('fl_shell_cream', step)
    return fn, L, 0.5 * L


KINDS = {'whelk': whelk, 'scallop': scallop, 'snail': snail, 'tulip': tulip}


def shells_layer(art):
    """All the shells: (coverage, colour, the soft long shadow they cast on the sand, the rim at their foot)."""
    cov, col = np.zeros((N, N)), np.zeros((N, N, 3))
    shadow, foot = np.zeros((N, N)), np.zeros((N, N))
    for kind, cx, cy, size, turn in LAY[art]['shells']:
        fn, sx, sy = KINDS[kind](size)
        a, c = _turned(sx, sy, turn, fn)
        half = a.shape[0] // 2
        one, tone = np.zeros((N, N)), np.zeros((N, N, 3))
        x0, y0 = int(round(cx)) - half, int(round(cy)) - half
        for j in range(a.shape[0]):
            for i in range(a.shape[1]):
                if a[j, i] and 0 <= x0 + i < N and 0 <= y0 + j < N:
                    one[y0 + j, x0 + i] = 1.0
                    tone[y0 + j, x0 + i] = c[j, i]
        # the low sun throws each shell's shadow to the right and a little toward us, paler as it goes
        mine = np.zeros((N, N))
        reach = int(round(0.42 * sy))
        for k in range(1, reach + 1):
            dy = int(round(0.30 * k)) + 1
            m = np.zeros((N, N))
            m[dy:, k:] = one[:N - dy, :N - k]
            mine = np.maximum(mine, m * (1 - 0.65 * k / reach))
        for _ in range(2):                              # its edge is soft
            q = np.pad(mine, 1, mode='edge')
            mine = np.maximum(mine * 0.8, sum(q[1 + b:N + 1 + b, 1 + a:N + 1 + a]
                                              for a in (-1, 0, 1) for b in (-1, 0, 1)) / 9)
        shadow = np.maximum(shadow, mine)
        f = np.zeros((N, N))
        f[1:] = one[:-1]
        foot = np.maximum(foot, f * (1 - one))
        col = np.where(one[..., None] > 0, tone, col)
        cov = np.maximum(cov, one)
    return cov, col, shadow * (1 - cov), foot * (1 - cov)


# ---- the wave

COME, GO = (4, 14), (15, 27)            # poses: the wave slides up the beach, rests a moment, and draws back
SWELL_IN = 28                           # the pose the next wave's crest first shows, out on the sea


def reach_at(p):
    """How far up the beach the wave has come at pose p, 0..1: quick at first, slowing to its furthest, then back."""
    p %= BEATS
    if p <= COME[0] or p >= GO[1]:
        return 0.0
    if p < COME[1]:
        u = (p - COME[0]) / (COME[1] - COME[0])
        return 1 - (1 - smoothstep(u) * 0.25 - u * 0.75) ** 1.2
    if p <= GO[0]:
        return 1.0
    u = (p - GO[0]) / (GO[1] - GO[0])
    return 1 - smoothstep(u)


_X = np.arange(N, dtype=float)


def shore(art):
    """The waterline at rest, a row for each column."""
    a, b = LAY[art]['shore']
    return a + (b - a) * _X / 63 + 1.0 * (vn(_X, 0, 13.0, 21) - 0.5)


def edge(art, p):
    """The water's edge at pose p, a row for each column: the wave comes furthest at the left, in one long lobe."""
    a, b = LAY[art]['reach']
    far = a + (b - a) * sstep(_X / 38.0) + 2.6 * (vn(_X, 0, 11.0, 22) - 0.5)
    return shore(art) + far * reach_at(p)


_WET = {}


def wetness(art, p):
    """How wet and shining the sand is, 0..1: full where the water has just been, dulling as it drains."""
    if art not in _WET:
        w = np.zeros((N, N))
        out = {}
        for q in range(2 * BEATS):                      # the second lap starts from what the first one left
            under = YY < edge(art, q)[None, :] + 0.5
            w = np.where(under, 1.0, w * 0.885)
            out[q % BEATS] = w.copy()
        _WET[art] = out
    return _WET[art][p % BEATS]


# ---- the birds

# Small sandpipers seen from the side, facing right: a level brown back over a white belly, a round head held
# forward, a straight dark bill, thin dark legs. Every row keeps the body longer than it is deep.
BIRD = {
    'stand': ['.....HH...',
              '....HHhkkk',
              '.BBBBww...',
              'bBBBwww...',
              '..wwww....',
              '...l.l....',
              '...l.l....'],
    'runa':  ['.....HH...',
              '....HHhkkk',
              '.BBBBww...',
              'bBBBwww...',
              '..wwww....',
              '...l.l....',
              '..l...l...'],
    'runb':  ['.....HH...',
              '....HHhkkk',
              '.BBBBww...',
              'bBBBwww...',
              '..wwww....',
              '....l.....',
              '....ll....'],
    'dip':   ['..........',
              '..BBB.....',
              '.BBBBHH...',
              'b.wwwwHhk.',
              '..wwww..kk',
              '...l.l....',
              '...l.l....'],
}
BIRD_INK = {'b': ('fl_shell_bird', 3.6), 'B': ('fl_shell_bird', 5.4), 'H': ('fl_shell_bird', 4.6),
            'h': ('fl_shell_bird', 8.6),
            'w': '#FFF6E6', 'k': ('fl_shell_bird', 1.0), 'l': ('fl_shell_bird', 0.6)}

RUN_OUT, RUN_BACK = (4, 13), (18, 28)


def bird_state(art, i, p):
    """(x of the sprite's left, row of the feet, sprite, facing) of bird i at pose p."""
    x0, x1, y0, y1 = LAY[art]['birds'][i]
    a, b = RUN_OUT
    c, d = RUN_BACK
    if p < a or p >= d:
        dips = {0: (1, 2, 30), 1: (3, 31), 2: (0, 29, 30)}[i]
        return x0, y0, 'dip' if p in dips else 'stand', 1
    if p < b:
        u = (p - a + 1) / (b - a)
        return round(x0 + (x1 - x0) * u), round(y0 + (y1 - y0) * u), 'runa' if (p + i) % 2 else 'runb', 1
    if p < c:
        return x1, y1, 'stand', 1 if p < c - 1 else -1
    u = (p - c + 1) / (d - c)
    return (round(x1 + (x0 - x1) * u), round(y1 + (y0 - y1) * u), 'runa' if (p + i) % 2 else 'runb',
            -1 if p < d - 1 else 1)


def draw_bird(im, art, i, p, wet):
    x, foot, name, face = bird_state(art, i, p)
    rows = BIRD[name]
    for j, row in enumerate(rows):
        for q, ch in enumerate(row if face > 0 else row[::-1]):
            if ch not in BIRD_INK:
                continue
            y = foot - len(rows) + 1 + j
            c = BIRD_INK[ch]
            # its broken reflection in the wet sand, half as tall
            m = foot + (len(rows) - 1 - j) // 2
            if 0 <= x + q < N and m < N and ch in 'bBHh':
                put(im, x + q, m, ramp('fl_shell_wet', 2.4), 0.42 * wet[m, x + q])
            put(im, x + q, y, c if isinstance(c, str) else ramp(*c))


# ---- the little coquina the wave rolls

COQUINA = {'flat': ['.Pw.', 'pPPw'], 'up': ['.wP.', 'wPPp']}


def coquina_at(art, p):
    x, y = LAY[art]['coquina']
    t = reach_at(p - 1)
    return int(round(x + 1 * t)), int(round(y + 4 * t)), 'up' if 0.15 < t < 0.85 else 'flat'


def draw_coquina(im, art, p):
    x, y, name = coquina_at(art, p)
    ink = {'p': ('fl_shell_lilac', 4.4), 'P': ('fl_shell_pink', 6.4), 'w': ('fl_shell_pink', 9.0)}
    for j, row in enumerate(COQUINA[name]):
        for i, ch in enumerate(row):
            if ch in ink:
                put(im, x + i, y + j, ramp(*ink[ch]))


# ---- one pose

_STILL = {}


def still(art):
    """What never moves: the sky, the sea's own colours, the sand dry and wet, and the shells."""
    if art in _STILL:
        return _STILL[art]
    L = LAY[art]
    hz = L['hz']
    sky = np.zeros((N, N, 3))
    for y in range(N):
        sky[y, :] = arr(sky_colour(art, y))
    base = shore(art)[None, :]
    # the sea: blue at the horizon, turquoise, then pale aqua over the sand, in long level bands
    d = np.clip((YY - hz) / np.maximum(1.0, base - hz), 0, 1.2)
    sea = ramp_img('fl_aqua', (1.7 if art else 2.2) + 4.1 * d + 1.3 * (vn(XX / 5.0, YY * 1.3, 2.0, 31) - 0.5))
    sea[hz] = lerp(sea[hz], arr('#F4CDB8'), np.full(N, 0.30))
    # the sand: damp near the sea, drier and paler toward us, in broad soft swells
    v = np.clip((YY - base) / (63 - base), 0, 1)
    dry = ramp_img('fl_shell_dry', (3.0 if art else 3.6) + 1.5 * v + 1.3 * (vn(XX / 2.2, YY, 4.0, 33) - 0.5)
                   + 0.5 * (vn(XX, YY, 1.6, 34) - 0.5))
    wet = ramp_img('fl_shell_wet', 4.4 + 1.2 * v + 0.8 * (vn(XX / 3.0, YY, 3.0, 35) - 0.5))
    mirror = ramp_img('fl_shell_mirror', 8.6 - 8.0 * v + 1.2 * (vn(XX / 5.0, YY, 2.0, 36) - 0.5))
    cov, col, shadow, foot = shells_layer(art)
    # small shells, only hinted: soft pale and rosy flecks two or three pixels long in a loose drift
    rnd = np.random.RandomState(38)
    crumbs = []
    top = float(shore(art).mean()) + (11 if art else 8)
    for _ in range(600):
        if len(crumbs) == (10 if art else 7):
            break
        x, y = rnd.randint(0, 62), rnd.randint(int(top), 63)
        if (x < 8 and y < top + 8 or cov[max(0, y - 1):y + 3, max(0, x - 2):x + 5].any()
                or any(abs(x - a) < 9 and abs(y - b) < 4 or y == b for a, b, _, _ in crumbs)):
            continue
        crumbs.append((x, y, rnd.randint(2, 4), ('fl_shell_cream', 'fl_shell_pink', 'fl_shell_lilac')[rnd.randint(3)]))
    _STILL[art] = dict(sky=sky, sea=sea, dry=dry, wet=wet, mirror=mirror, cov=cov, col=col, shadow=shadow, foot=foot,
                       crumbs=crumbs)
    return _STILL[art]


def lace(art, p):
    """The foam's net, 0..1: thin wandering threads round stretched cells, fixed to the sand but for a slow slide."""
    X, Y = XX / 3.0, YY * 1.1
    X = X + 2.2 * (vn(XX, YY, 6.0, 51) - 0.5)
    ix, iy = np.floor(X / 2.6), np.floor(Y / 2.6)
    d1, d2 = np.full((N, N), 9.0), np.full((N, N), 9.0)
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            cx, cy = ix + ox, iy + oy
            dd = np.hypot(X / 2.6 - cx - _hash(cx, cy, 52), Y / 2.6 - cy - _hash(cx, cy, 53))
            d2 = np.where(dd < d1, d1, np.minimum(d2, dd))
            d1 = np.minimum(d1, dd)
    return 1 - sstep((d2 - d1) / 0.26)


_LACE = {}


def crest_at(p):
    """The next wave out on the sea: how far in it has come, 0 (first seen) .. 1 (at the waterline), or None."""
    q = (p - SWELL_IN) % BEATS
    span = BEATS - SWELL_IN + COME[0]
    return q / span if q <= span else None


def frame_at(p, art):
    S = still(art)
    hz = LAY[art]['hz']
    e = edge(art, p)[None, :]
    w = wetness(art, p)
    # sand: dull and warm where dry, darker where damp, and a mirror of the low sky where it shines
    gloss = np.clip((w - 0.10) / 0.9, 0, 1)
    im = lerp(S['dry'], S['wet'], 0.92 * sstep(w / 0.55))
    im = lerp(im, S['mirror'], 0.74 * gloss ** 1.2)
    im = im * (1 - S['shadow'] * 0.44)[..., None] + arr('#3C2A5C') * (S['shadow'] * 0.16)[..., None]
    for x, y, n, name in S['crumbs']:
        for i in range(n):
            put(im, x + i, y, ramp(name, 7.2 - 1.6 * (i == n - 1)), 0.40)
            put(im, x + i + 1, y + 1, ramp('fl_shell_wet', 2.4), 0.30)
    # the water: clear and thin at its edge, deepening to the sea's own colours behind
    deep = (e + 0.5 - YY)
    body = sstep((shore(art)[None, :] + 1.5 - YY) / 5.0)
    sheet = np.clip(0.44 + 0.07 * deep, 0, 0.86)
    sheet = np.maximum(sheet, body)
    water = lerp(ramp_img('fl_aqua', 6.8 - 0.09 * np.clip(e - YY, 0, 14)), S['sea'], body)
    wash = lerp(im, water, sheet)
    inside = deep > 0
    im = np.where(inside[..., None], wash, im)
    # the lace the wave trails, thinning as it drains away
    if art not in _LACE:
        _LACE[art] = lace(art, 0)
    t = reach_at(p)
    if t > 0 or p == GO[1]:
        near = np.exp(-np.clip(deep - 1, 0, 99) / (2.0 + 2.2 * t)) * (deep > 0)
        near = near * sstep((YY - shore(art)[None, :] + 1) / 5.0)
        im = lerp(im, arr('#FFF8EC'), _LACE[art] * near * 0.62 * min(1.0, 4 * t))
    # foam left on the sand just behind a retreating edge
    if p > GO[0]:
        left = wetness(art, p)
        im = lerp(im, arr('#FFF4E6'), _LACE[art] * sstep((left - 0.62) / 0.38) * (~inside) * 0.34)
    # the edge itself: one thin bright line
    for x in range(N):
        y = int(math.floor(e[0, x] + 0.5))
        bright = 0.62 + 0.30 * min(1.0, 2 * t)
        put(im, x, y, '#FFFAF0', bright)
        put(im, x, y + 1, ramp('fl_shell_wet', 2.6), 0.30)
    # the sky, and the next wave's crest out on the sea
    im[:hz] = S['sky'][:hz]
    c = crest_at(p)
    if c is not None and c < 1:
        row = hz + 2 + (shore(art) - 1.0 - hz - 2) * c
        for x in range(N):
            fy = row[x] + 0.8 * (float(vn(x, 0, 9.0, 41)) - 0.5)
            y = int(math.floor(fy))
            a = min(1.0, 0.35 + 1.1 * c) * (0.55 + 0.45 * float(vn(x, 3, 7.0, 42)))
            if y < e[0, x] - 0.5:
                put(im, x, y + 2, ramp('fl_aqua', 3.4), 0.5 * a)
                put(im, x, y, '#FFFAF0', a * (1 - 0.8 * (fy - y)))
                put(im, x, y + 1, '#FFFAF0', a * (0.2 + 0.8 * (fy - y)))
    for i in (2, 1, 0):
        draw_bird(im, art, i, p, np.maximum(w, 0.5))
    draw_coquina(im, art, p)
    # the shells stand in it all; where the water lies round them a pale collar shows at their foot
    im = lerp(im, arr('#FFF8EC'), S['foot'] * (deep > 1) * 0.5)
    im = np.where(S['cov'][..., None] > 0, S['col'], im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'beach')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 29, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
