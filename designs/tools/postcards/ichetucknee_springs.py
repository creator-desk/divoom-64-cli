"""ichetucknee-springs: Ichetucknee, the second design of the Florida series.

The picture. A clear spring river on a March mid-morning, seen from a little above the water as it winds toward us
out of the far distance between banks of bald cypress. The cypress stand on both banks, their grey-brown trunks
flaring into buttressed feet at the water, a few knees poking up beside them. Their feathery green canopy arches
overhead, lit yellow-green where the sun comes through and hung with ragged grey-green beards of Spanish moss. The
light is green and gold: the sun is up to the left, its shafts slant down through the gaps in the canopy, and its
dapples lie on the water. The water is crystal clear: pale aqua over white sand in the shallows, turquoise in the
run, a deeper blue-green on the outside of each bend, where the far reach shines gold-green under the trees. Through
it you see the sand bottom, rippled and netted with light, and clumps of bright green eelgrass, their ribbons
streaming one by one toward us in the current, sand between the clumps. A fallen cypress log reaches from the right
bank into the river, and a river otter lies along it, head up toward the water. No people, no signs, no lettering.

Something alive. The otter slips off the log: it crouches, slides down the log, and goes into the water head first
with a small splash ring; it swims a short way under the clear water as a dark sleek shape over the sand, its
shadow following it, then surfaces with a ring of its own and swims off downstream past the near edge. After a
quiet, a fresh otter lopes in along the log from the bank and lies down where the first one lay. The eelgrass
streams and sways in the current, the sun's dapples wander over the water and the light's net drifts on the sand,
two leaves float downstream, and the moss sways.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the otter on the log. It crouches (CROUCH), slides
(SLIDE), dives (DIVE), swims under (SWIM), surfaces (SURFACE) and swims away (AWAY); a fresh otter lopes in (ENTER)
and lies down. Then everything is as in frame 0. The otters are fixed hand-drawn sprites, facing left,
never rotated, and nothing in them is a dark dot that could read as an eye.

The series' light is Manatee Spring's (manatee_spring.py on florida-a): its ramps, its water(d) and its text pair
are copied here unchanged. The clock and the date read 4.5:1 or better on its sky up to step 3.2 of fl_sky. This
picture adds:

    fl_ichetucknee_otter   the river otter: dark wet brown, a warm lit sheen along the back, a pale throat
    fl_ichetucknee_moss    Spanish moss: a grey-green in shade to a pale silvery sage in the sun
    fl_ichetucknee_haze    the far reach under the trees: a hazy blue-green to a warm gold-green glow
    fl_ichetucknee_bend    the deep water on the outside of a bend: deep blue-green to a clear jade

The face. The clock and the date sit on a patch of still morning-blue sky between the canopy's two arches, which
come down the side columns; the far trees stay below row 26 between them. Everything that moves lies on the river
below row 29 or in the side columns. The art version raises the far reach to the middle of the panel and closes
the canopy overhead with a gap of sky over the far reach.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'ichetucknee-springs'
FRAMES, SPEED = 48, 200
META = {"title": "Ichetucknee", "category": "nature",
        "description": "A crystal-clear spring river winds under bald cypress and Spanish moss, eelgrass streaming "
                       "over white sand, as a river otter slips off a log into the water. #florida #otter #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

# ---- the Florida series' light (as in manatee_spring.py): bright aqua water, white sand, clear morning blue

pk.register_ramps({
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    'fl_aqua': pk.make_ramp(['#061E5C', '#0A3888', '#0C5CA8', '#0E86B8', '#14ACC0', '#3ECAC6', '#86E2D4',
                             '#CCF6EA']),
    'fl_sand': pk.make_ramp(['#5C5246', '#887A64', '#B4A284', '#D4C4A2', '#E8DCBE', '#F6EED8', '#FFFBF0']),
    'fl_cypress': pk.make_ramp(['#071A18', '#0E2C22', '#17402A', '#225A32', '#33743A', '#4E9044', '#78AE52',
                                '#A8CC6E']),
    'fl_palm': pk.make_ramp(['#0A1A14', '#132E20', '#1E462C', '#2E623A', '#467E48', '#66A05C', '#98C47E']),
    'fl_sunset': pk.make_ramp(['#2A1048', '#561A62', '#8E2A70', '#C84474', '#EE6E78', '#FF9C84', '#FFC890',
                               '#FFE8BC']),
    'fl_bark': pk.make_ramp(['#1E1612', '#3A2C24', '#5C4A3C', '#7E6A58', '#A08C78', '#C2B2A0', '#E0D6C8']),
    'fl_eelgrass': pk.make_ramp(['#062A2A', '#0C4236', '#145C40', '#21784A', '#349450', '#52AE5A', '#80C86C']),
})

# ---- this picture's materials

pk.register_ramps({
    # the river otter: dark wet brown, a warm lit sheen along the back, a pale throat
    'fl_ichetucknee_otter': pk.make_ramp(['#1C120E', '#2E1E16', '#46301F', '#64462C', '#86643E', '#AE8C62',
                                          '#D2BC94']),
    # Spanish moss: a grey-green in shade to a pale silvery sage in the sun
    'fl_ichetucknee_moss': pk.make_ramp(['#2A3A30', '#46584A', '#687A64', '#8C9C80', '#B0BC9C', '#D2DABC']),
    # the far reach under the trees: a hazy blue-green to a warm gold-green glow
    'fl_ichetucknee_haze': pk.make_ramp(['#123A36', '#1E5446', '#3A7452', '#68945A', '#A2B868', '#D6D88C',
                                         '#F4EEB8']),
    # the deep water on the outside of a bend: deep blue-green to a clear jade
    'fl_ichetucknee_bend': pk.make_ramp(['#06303E', '#0A4A58', '#0E6670', '#148480', '#2CA492', '#62C4AA',
                                         '#A6E2CC']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def sky_stops(art):
    """The sky through the canopy. Face: deep azure overhead, a strong clear blue behind the clock and the date (at
    or below step 3.2 of fl_sky, where the text pair reads 4.5:1), paling a little low behind the far trees. Art:
    the gap over the far reach, paler."""
    if art:
        return [(0, ramp('fl_sky', 2.6)), (8, ramp('fl_sky', 3.6)), (16, ramp('fl_sky', 5.0)),
                (24, ramp('fl_sky', 6.2)), (63, ramp('fl_sky', 6.2))]
    return [(0, ramp('fl_sky', 2.3)), (8, ramp('fl_sky', 2.6)), (16, ramp('fl_sky', 2.9)), (25, ramp('fl_sky', 3.1)),
            (28, ramp('fl_sky', 4.6)), (31, ramp('fl_sky', 6.0)), (63, ramp('fl_sky', 6.0))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def water(d):
    """The colour clear spring water lends to what lies d deep (0 at the surface, about 0.3 the run's sand, 1 the
    deepest), and how strongly, 0..1: pale aqua and faint in the shallows, turquoise, sapphire in the deeps."""
    d = min(1.0, max(0.0, d))
    return ramp('fl_aqua', 7.4 - 6.4 * d ** 0.75), 1 - math.exp(-3.4 * d)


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



# ---- the river's course

# H: the row where the river's far end meets the trees. COURSE: the river's centre (x) at fractions v of the way
# from there (0) to the panel's foot (1): it comes out of the far trees right of the middle, swings left, right
# round a wide bend, and back left toward us, widening as it nears, as it would in perspective. log: the fallen log, from its
# root on the right bank (off the panel's edge) to its tip in the river.
LAY = {
    True: dict(H=25.0, log=((66.0, 36.0), (36.0, 47.0))),
    False: dict(H=31.0, log=((66.0, 43.0), (39.0, 52.0))),
}
COURSE = [(0.0, 39.0), (0.07, 36.0), (0.16, 32.0), (0.26, 34.5), (0.42, 41.5), (0.60, 38.5), (0.80, 33.0), (1.0, 29.0)]


def _course_x(v):
    """The centre line through COURSE, a smooth Catmull-Rom curve."""
    pts = COURSE
    v = min(1.0, max(0.0, v))
    i = 0
    while i < len(pts) - 2 and v > pts[i + 1][0]:
        i += 1
    p0 = pts[max(0, i - 1)][1]
    p1, p2 = pts[i][1], pts[i + 1][1]
    p3 = pts[min(len(pts) - 1, i + 2)][1]
    t = (v - pts[i][0]) / (pts[i + 1][0] - pts[i][0])
    return 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3)
                  * t ** 3)


def vpos(art, y):
    H = LAY[art]['H']
    return (y + 0.5 - H) / (N - H)


def course(art, y):
    """(centre x, half-width) of the river at row y."""
    v = vpos(art, y)
    return _course_x(v), 0.6 + 27.0 * max(0.0, v) ** 1.15


def edges(art, y):
    cx, hw = course(art, y)
    v = vpos(art, y)
    a = (0.5 + 3.0 * v) * (float(vn(0, y, 3.2, 5 if art else 6)) - 0.5)           # small coves and points
    b = (0.5 + 3.0 * v) * (float(vn(0, y, 3.8, 15 if art else 16)) - 0.5)
    return cx - hw + a, cx + hw + b


def bend(art, y):
    """How the river bends at row y, -1..1: positive where its outer, deep side is on the right."""
    v = vpos(art, y)
    a, b, c = _course_x(v - 0.05), _course_x(v + 0.05), _course_x(v)
    return float(np.clip((2 * c - a - b) * 0.8, -1, 1))


# ---- caustics and dapples: the sun's light on the sand, drifting

WAVES = [((0.83, 0.31), 1, 0.0, 5.2), ((-0.42, 0.81), -1, 1.7, 6.4), ((0.21, -0.88), 1, 3.1, 7.6)]


def persp(art):
    """Screen to river-bed coordinates: features shrink toward the far reach."""
    H = LAY[art]['H']
    v = np.clip((YY + 0.5 - H) / (N - H), 0.04, 1)
    sq = 0.3 + 0.7 * v
    return (XX - 32) / sq, (YY - H) / sq * 1.6 / (0.5 + v), v


def caustic(art, p):
    """The caustic net at pose p, 0..1, as in manatee_spring.py: bright where three slow interfering ripples cancel,
    each travelling one wavelength a loop, so the net drifts and closes."""
    X, Y, v = persp(art)
    wx = 3.2 * (vn(X, Y, 5.0, 11) - 0.5)
    wy = 3.2 * (vn(X, Y, 5.0, 12) - 0.5)
    total = 0.0
    for (ux, uy), dirn, ph, wave in WAVES:
        k = 2 * math.pi / wave
        total = total + np.sin(k * (ux * (X + wx) + uy * (Y + wy)) + ph + dirn * 2 * math.pi * p / BEATS)
    lines = np.exp(-(total / 0.6) ** 2)
    return np.round(lines * 4) / 4


def dapple(art, p):
    """The sun's dapples through the canopy, 0..1: large soft patches of light that wander round a small circle as
    the leaves above move, closing the loop. Large and smooth, so nothing small blinks."""
    a = 2 * math.pi * p / BEATS
    X, Y, v = persp(art)
    X, Y = 0.8 * X + 0.5 * Y, 0.8 * Y - 0.35 * X                 # aslant, so no patch has an upright edge
    sx, sy = X + 2.0 * math.cos(a), Y + 1.4 * math.sin(a)
    n = 0.65 * vn(sx, sy, 8.0, 31) + 0.35 * vn(sx, sy, 4.0, 32)
    return sstep((n - 0.28) / 0.32)


# ---- the light: shafts from the canopy's gap, up to the left, slanting down to the right

SHAFTS = {True: [((27.0, 4.0), 2.6, 0.9), ((38.5, 2.0), 1.8, 0.7)], False: [((6.0, 12.0), 2.2, 0.8)]}
SUN = (0.36, 1.0)                          # the shafts' direction, down and to the right


def shafts(art):
    """The light shafts, 0..1: soft bands along the sun's direction from the gap, about 2.6 px soft at the edge,
    fading as they go."""
    out = np.zeros((N, N))
    ux, uy = SUN
    ln = math.hypot(ux, uy)
    ux, uy = ux / ln, uy / ln
    for (x0, y0), w, k in SHAFTS[art]:
        px, py = XX + 0.5 - x0, YY + 0.5 - y0
        s = px * ux + py * uy
        t = np.abs(-px * uy + py * ux)
        band = 1 - sstep((t - w * 0.5) / 2.6)
        band *= sstep((s - 6.0) / 6.0) * np.exp(-np.maximum(s, 0) / 55.0) * k
        out = np.maximum(out, band)
    tops = np.array([crown_line(art, x) for x in range(N)])
    return out * sstep((YY - tops[None, :]) / 3.0)


# ---- the eelgrass: tresses of ribbons streaming toward us, sand between them

# each tress: (how far down the river v, place across it -1..1, size), leaving the otter's way over open sand
TRESSES = [(0.10, 0.2, 1.0), (0.20, -0.45, 1.0), (0.36, -0.55, 1.1), (0.47, 0.72, 0.8),
           (0.50, -0.72, 0.8), (0.58, 0.40, 1.1), (0.70, 0.80, 0.8), (0.76, -0.80, 0.9), (0.77, 0.22, 1.0)]


def flow(art, x, y):
    """Pixels the current carries sideways for each row it comes toward us: along the river's course, fanning out
    from the far reach as it nears."""
    cx, _ = course(art, y)
    nx, _ = course(art, y + 1)
    return 0.6 * (nx - cx) + 0.55 * (x - cx) / max(3.0, y - LAY[art]['H'])


def eelgrass(art, p):
    """The eelgrass at pose p: (colour, coverage). Each tress is a handful of ribbons from one dark root, side by
    side in three greens, streaming downstream to ragged tips of unlike length with sand between them. A slow wave
    runs down each tress, swinging it a pixel either side, on the beat."""
    H = LAY[art]['H']
    col = np.zeros((N, N, 3))
    cov = np.zeros((N, N))
    for i, (v, off, size) in enumerate(TRESSES):
        rnd = np.random.RandomState(300 + i)
        y0 = H + v * (N - H)
        cx, hw = course(art, y0)
        x0 = cx + off * hw * 0.85
        ln, wd = (3.0 + 15.0 * v) * size * (1.0 if art else 0.85), (1.0 + 6.0 * v) * size
        count = max(2, int(round(wd)) + 1)
        for k in rnd.permutation(count):
            o = k / (count - 1) - 0.5
            tone = (4.6, 6.6, 5.6)[k % 3] + rnd.uniform(-0.3, 0.3)
            n = int(round(ln * rnd.uniform(0.6, 1.05)))
            x, last = x0, None
            for j in range(n + 1):
                u = j / max(1, n)
                y = int(round(y0)) + j
                wave = 1.1 * u * math.sin(2 * math.pi * (p / 16.0 + 0.37 * i - 0.6 * u))
                xx = int(round(x + o * wd * (0.35 + 0.65 * min(1.0, 2.2 * u)) + wave))
                for q in range(min(xx, last), max(xx, last) + 1) if last is not None and abs(xx - last) > 1 else (xx,):
                    if 0 <= q < N and 0 <= y < N:
                        col[y, q] = arr(ramp('fl_eelgrass', tone - 2.2 * (1 - u) ** 5 + 1.4 * u))
                        cov[y, q] = 1.0
                last = xx
                x += flow(art, x, y)
    return col, cov


# ---- the still picture: sky, the far reach, the banks and their cypress, the canopy

def billows(im, cx, cy, r, ramp_name, base, seed, clip=None, n=9, feather=0.5, dark=None):
    """A soft clump of foliage: a dark body, its billows lit up and to the left, feathery at the edge. dark(x, y):
    where it must stay dark (behind the clock), the most light it may take there."""
    rnd = np.random.RandomState(seed)
    pts = [(cx + rnd.uniform(-r, r) * 0.8, cy + rnd.uniform(-r, r) * 0.6, rnd.uniform(0.5, 0.9) * r)
           for _ in range(n)]
    for y in range(int(cy - r - 2), int(cy + r + 3)):
        for x in range(int(cx - r - 2), int(cx + r + 3)):
            if not (0 <= x < N and 0 <= y < N) or (clip and not clip(x, y)):
                continue
            best = None
            for bx, by, br in pts:
                dd = math.hypot(x + 0.5 - bx, (y + 0.5 - by) * 1.15) / br
                dd += feather * (float(vn(x * 1.7, y * 1.7, 1.0, seed + 5)) - 0.5) * 0.5
                if dd < 1 and (best is None or by > best[1]):
                    best = (bx, by, br, dd)
            if best is None:
                continue
            bx, by, br, dd = best
            lit = max(0.0, ((bx - x - 0.5) * 0.6 + (by - y - 0.5)) / br)
            s = base + 2.8 * lit - 1.2 * dd ** 3 + 0.8 * (float(vn(x, y, 1.3, seed)) - 0.5)
            if dark:
                s = min(s, dark(x, y))
            put(im, x, y, ramp(ramp_name, s), min(1.0, (1 - dd) * 3))


def crown_line(art, x):
    """The top of the far trees: rounded crowns, low over the far reach and climbing to either side into the
    canopy, so that the sky between is a natural opening."""
    d = abs(x - 35.0) if art else abs(x - 31.5)
    bump = 4.0 * float(vn(x, 0, 3.2, 3)) if art else 2.6 * float(vn(x, 0, 2.6, 3))
    if art:
        return 12.5 + bump - 16.0 * smoothstep((d - 9.0) / 12.0)
    return 24.3 + bump - 20.0 * smoothstep((d - 14.0) / 11.0)


def interior(im, art):
    """Under the canopy: the forest's depth behind the trunks, a hazy blue-green, glowing gold-green toward the far
    reach where the sun comes down through the gap, with faint far trunks. Over it, the far trees' rounded crowns
    lit from above."""
    H = LAY[art]['H']
    cx = _course_x(0.0) - 1
    for x in range(N):
        top = crown_line(art, x)
        for y in range(max(0, int(top)), int(H) + 3):
            if y >= N:
                break
            g = math.exp(-((x + 0.5 - cx) / (8.0 if art else 7.0)) ** 2)
            low = min(1.0, max(0.0, (y - top) / max(1.0, H - top)))
            far_trunk = float(vn(x * 1.3, y * 0.15, 1.0, 4)) < 0.12
            s = (1.7 if art else 2.2) + 3.4 * g * (0.5 + 0.5 * low) + 0.8 * (float(vn(x, y, 2.0, 5)) - 0.5)
            s += (0.8 if g > 0.3 else -0.5) * far_trunk * (0.4 + low)
            put(im, x, y, ramp('fl_ichetucknee_haze', s), min(1.0, y + 1 - top))
    # the far crowns: overlapping billows lit from above, brightest over the far reach
    rnd = np.random.RandomState(7 if art else 8)
    lo, hi = (14, 54) if art else (11, 53)
    for _ in range(18 if art else 14):
        x = rnd.uniform(lo, hi)
        g = math.exp(-((x - cx) / 10.0) ** 2)
        r = rnd.uniform(2.2, 3.4) if art else rnd.uniform(1.6, 2.4)
        y = crown_line(art, int(x)) + r * 0.7
        clip = None if art else (lambda xx, yy: yy >= 24 or not 17 <= xx <= 45)
        billows(im, x, y, r, 'fl_ichetucknee_haze', 2.4 + 2.2 * g, int(rnd.randint(0, 9999)), clip, n=6,
                feather=0.8)


def bank_ground(im, art):
    """The banks either side of the river: a dark forest floor of ferns and low palmetto, dappled gold-green where
    the sun reaches it, a 1 px edge of sand or dark wet roots at the water."""
    H = LAY[art]['H']
    cx, _ = course(art, H)
    for x in range(N):                           # low shrubs along the far edge, so the ground has no ruled line
        if abs(x - cx) > 2.5:
            top = H - 0.5 - 4.0 * float(vn(x, 0, 2.8, 66)) * min(1.0, abs(x - cx) / 10.0)
            for y in range(int(top), int(H)):
                put(im, x, y, ramp('fl_palm', 2.6 + 1.6 * (y - top < 1.2)), min(1.0, y + 1 - top))
    for y in range(int(H), N):
        l, r = edges(art, y)
        v = max(0.0, vpos(art, y))
        for x in range(N):
            if l <= x + 0.5 <= r:
                continue
            d = min(abs(x + 0.5 - l), abs(x + 0.5 - r))
            sun = float(vn(x / (0.3 + v), y * 1.8 / (0.3 + v), 4.0, 61))
            s = (2.6 if art else 3.1) + 1.6 * v + 2.6 * sstep((sun - 0.5) / 0.12) + 0.9 * (float(vn(x * 1.5, y, 1.2, 62)) - 0.5)
            c = ramp('fl_palm', s)
            if d < 1.0:
                c = (ramp('fl_sand', 3.4 + 2.2 * v) if float(vn(x, y, 4.0, 64)) > 0.42 else
                     ramp('fl_bark', 2.0 + 1.0 * v))                     # sand here, a wet root-bound lip there
            put(im, x, y, c)


# trunks: (foot x, foot row, width up the trunk, flare at the foot, lean) by version, far ones first
TRUNKS = {
    True: [(19.5, 27.0, 1.2, 1.0, -0.01),
           (48.5, 29.0, 1.4, 1.2, 0.01), (13.0, 31.0, 2.0, 1.8, -0.02), (56.5, 32.0, 2.2, 2.0, 0.02),
           (5.0, 36.0, 2.8, 2.6, -0.02), (60.5, 41.0, 2.6, 2.6, 0.0), (2.5, 61.0, 5.4, 4.6, -0.04),
           (60.5, 63.5, 5.6, 4.6, 0.05)],
    False: [(15.0, 31.5, 0.9, 0.7, 0.0), (48.5, 32.0, 1.0, 0.8, 0.0), (8.0, 36.0, 2.0, 1.8, -0.02),
            (56.5, 35.5, 2.0, 2.0, 0.02), (3.0, 47.0, 3.4, 3.4, -0.03), (60.5, 63.5, 4.8, 4.0, 0.05)],
}


def trunk_half(w, flare, h):
    fh = 2.5 + 2.4 * flare
    return 0.5 * w + flare * math.exp(-h / fh) * (1 + 0.25 * math.sin(h * 1.7))


def trunk(im, fx, fy, w, flare, lean, art):
    """A bald cypress trunk: tall and straight, grey-brown and furrowed up and down, lit on its left, rising into
    the canopy, its foot flaring into buttresses. On the face, between the side columns it starts under the far
    crowns."""
    for y in range(0, int(fy) + 1):
        h = fy - y
        cx = fx + lean * h
        half = trunk_half(w, flare, h)
        if not art and y < crown_line(art, int(cx)) + 2:
            continue
        for x in range(int(cx - half) - 1, int(cx + half) + 2):
            cov = min(1.0, half + 0.5 - abs(x + 0.5 - cx))
            if cov <= 0:
                continue
            u = (x + 0.5 - cx) / max(half, 0.5)            # -1 left .. 1 right
            furrow = float(vn(x * 2.2 - cx * 2.2, y * 0.2, 1.0, int(fx * 7)))
            s = 4.0 - 2.2 * u - 1.2 * (furrow < 0.3) * (abs(u) < 0.8) + 0.5 * min(1.0, w / 3.0)
            s -= 1.4 * max(0.0, 1 - h / 1.5)                    # the wet foot
            put(im, x, y, ramp('fl_bark', s), cov)


KNEES = {True: [(21.5, 29.0, 2), (16.0, 32.5, 3), (9.5, 37.0, 2), (49.0, 41.5, 3), (7.5, 62.0, 4), (54.5, 63.0, 3)],
         False: [(11.0, 37.5, 2), (6.5, 48.5, 3), (52.0, 37.0, 2), (55.5, 63.0, 3)]}


def knees(im, art):
    """Cypress knees: a few short rounded stumps by the water near the trunks' feet, lit on the left: two or
    three rows tall, never a single dot."""
    for kx, ky, h in KNEES[art]:
        for j in range(h):
            half = 0.45 + 0.5 * j / max(1, h - 1)
            for x in range(int(kx - half) - 1, int(kx + half) + 2):
                cov = min(1.0, half + 0.5 - abs(x + 0.5 - kx))
                if cov > 0:
                    u = (x + 0.5 - kx) / max(half, 0.5)
                    put(im, x, int(ky) - h + 1 + j, ramp('fl_bark', 4.8 - 1.8 * u - 1.2 * j / h), cov)


def canopy_lower(art, x):
    """The canopy's lower edge, ragged: low at the sides and arching up over the river to the gap (art) or along
    the panel's top edge over the clock (face)."""
    if art:
        side = (abs(x - 35.0) / 30.0) ** 1.6
        return 8.0 + 9.0 * side + 4.0 * (float(vn(x, 0, 4.0, 81)) - 0.5)
    d = abs(x - 31.5) / 31.5
    return 0.6 + 19.0 * d ** 3.2 + 3.0 * (float(vn(x, 0, 3.4, 81)) - 0.4) * min(1.0, 1.6 * d)


def canopy_hole(art, x, y):
    """The gap of sky over the far reach (art), from large smooth shapes so its edge never makes small letters."""
    if not art:
        return False
    g = math.exp(-((x + 0.5 - 35.0) / 11.0) ** 2 - ((y + 0.5 - 6.0) / 6.0) ** 2)
    return g > 0.2 and g + 0.45 * (float(vn(x, y, 6.0, 82)) - 0.5) + 0.35 * (float(vn(x, y, 2.4, 86)) - 0.5) > 0.42


def face_dark(x, y):
    """Behind the clock and the date on the face (x 17-45, rows 4-24) the canopy stays dark enough for the text."""
    return 2.2 if 16 <= x <= 46 and 3 <= y <= 24 else 99.0


def canopy(im, art):
    """The canopy: a dark body of foliage arching over the river from both banks, then many overlapping feathery
    billows lit up and to the left. Art: it closes overhead but for a gap of sky over the far reach. Face: it
    comes down the side columns and arches along the top edge, leaving the clock a patch of still sky."""
    for x in range(N):
        e = canopy_lower(art, x)
        for y in range(0, int(e) + 1):
            if canopy_hole(art, x, y):
                continue
            put(im, x, y, ramp('fl_cypress', 2.0 + 1.2 * float(vn(x, y, 2.0, 83))), min(1.0, e + 0.5 - y))
    rnd = np.random.RandomState(87 if art else 85)
    placed = 0
    while placed < (96 if art else 60):
        if art:
            x = rnd.uniform(-3, 67)
            e = canopy_lower(art, int(min(63, max(0, x))))
            y = rnd.uniform(-3, e - 1.0)
            if canopy_hole(art, int(min(63, max(0, x))), int(max(0, y))):
                continue
            r = rnd.uniform(2.6, 4.4)
        else:
            x = 31.5 + rnd.choice([-1, 1]) * rnd.uniform(6, 35)
            y = rnd.uniform(-3, canopy_lower(art, min(63, max(0, int(x)))) - 1.0)
            r = rnd.uniform(2.2, 3.6)
        placed += 1
        if art:
            clip = (lambda xx, yy: not canopy_hole(True, xx, yy) or yy > 14)
            dark = None
        else:
            clip = (lambda xx, yy: yy <= canopy_lower(False, xx) + 1.5)
            dark = face_dark
        billows(im, x, y, r, 'fl_cypress', 4.6 + 1.4 * (y < 10), int(rnd.randint(0, 9999)), clip, n=7,
                feather=1.2, dark=dark)


# Spanish moss: (x, top row, strand lengths left to right, sway phase) by version; ragged beards of unlike length
MOSS = {
    True: [(7.0, 13, (6, 10, 7), 0.0), (15.0, 12, (5, 9, 4), 0.55), (23.0, 9, (3, 7, 4), 0.3),
           (44.0, 8, (4, 8, 5), 0.45), (51.0, 12, (7, 12, 8), 0.8)],
    False: [(3.0, 14, (6, 10), 0.0), (8.0, 11, (9,), 0.4), (56.0, 10, (9,), 0.25),
            (58.0, 13, (8, 13), 0.6)],
}


def moss(im, art, p):
    """The Spanish moss: ragged grey-green beards hanging from the canopy, a few strands side by side of unlike
    length, lit on the left. Each strand's lower part sways a pixel either side, slowly, on the beat."""
    for mx, top, strands, ph in MOSS[art]:
        sway = math.sin(2 * math.pi * (p / 16.0 + ph))
        for i, ln in enumerate(strands):
            t0 = top + (i % 2)
            for j in range(ln):
                u = j / max(1, ln - 1)
                x = int(mx) + i + int(round(0.9 * sway * u * u))
                s = 6.6 - 0.9 * i - 1.4 * u + 0.5 * (float(vn(mx + i, t0 + j, 1.2, 91)) - 0.5)
                put(im, x, t0 + j, ramp('fl_ichetucknee_moss', s), 1.0 if u < 0.8 else 0.75)


# ---- the log and the otters

def log_geom(art):
    (x0, y0), (x1, y1) = LAY[art]['log']
    return x0, y0, x1, y1


def draw_log(im, art):
    """The fallen cypress log: silvered grey bark lit along its top, from the right bank out into the river, its far
    end going under."""
    x0, y0, x1, y1 = log_geom(art)
    ln = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / ln, (y1 - y0) / ln
    for y in range(N):
        for x in range(N):
            px, py = x + 0.5 - x0, y + 0.5 - y0
            s = px * ux + py * uy
            t = px * uy - py * ux                      # < 0 above the log's line, > 0 below
            if not -0.5 <= s <= ln + 0.5:
                continue
            w = 1.5 - 0.4 * s / ln
            if abs(t) > w + 0.5:
                continue
            a = min(1.0, w + 0.5 - abs(t))
            k = (t + w) / (2 * w)                      # 0 its lit top .. 1 its shaded underside
            c = ramp('fl_bark', 8.2 - 4.6 * k + 0.7 * (float(vn(s, 0, 2.0, 81)) - 0.5))
            sub = smoothstep((s / ln - 0.86) / 0.14)
            wc, wa = water(0.22)
            put(im, x, y, mix(c, wc, wa * sub), a)


def log_point(art, f):
    """The top of the log, f of the way from its root to its tip: (x, row of the top surface)."""
    x0, y0, x1, y1 = log_geom(art)
    return x0 + f * (x1 - x0), y0 + f * (y1 - y0) - 1.5


# The otter, facing left: the head (H) and its paler muzzle (M), a pale throat (c), the back's wet lit sheen (L),
# the body (B) and its shaded belly (D), a long thick tail tapering to its tip (T, t), short dark feet (f). No eye.
# Letters: (step on fl_ichetucknee_otter, coverage). w marks a pixel of the dive that is already under water.
OTTER_LEGEND = {'H': (3.2, 1.0), 'M': (5.6, 1.0), 'c': (8.8, 1.0), 'L': (5.0, 1.0), 'B': (2.6, 1.0),
                'D': (1.0, 1.0), 'T': (2.4, 1.0), 't': (3.0, 0.6), 'f': (0.6, 1.0)}
OTTER_SPRITES = {
    # lying along the log, the head raised toward the water, the hips arched
    'rest': ['.HHL.......',
             'MHHB.LLL...',
             '.ccBLBBBB..',
             '..BBBBBBTTt'],
    # crouched to go: the head down to the water, the hips up
    'crouch': ['.....LLL...',
               '.HLLBBBBB..',
               'MHBBBBDBBTt'],
    # sliding down the log head first
    'slide': ['.......LTt',
              '....LLBB..',
              '.HLBBDf...',
              'MHBD......'],
    # head and shoulders in, the hips and tail up
    'dive': ['......Tt',
             '....LBT.',
             '..LBB...',
             'MHBD....'],
    # swimming under: long, low and sleek, the legs tucked
    'swim': ['.HLLLLL....',
             'MHHBBBBBTTt',
             '....BB.....'],
    # the head up at the surface, the back just under
    'surface': ['.HL........',
                'MHHLLLL....',
                '.DDDDDDDTTt'],
    # loping in along the log: the back arched, then stretched
    'lope_a': ['.HL.LLL....',
               'MHBBBBBB...',
               '..B...BBTTt'],
    'lope_b': ['.HHL.......',
               'MHHLLLLL...',
               '.cB...BBTTt'],
}


def otter_grid(name, facing):
    rows = OTTER_SPRITES[name]
    w = max(len(r) for r in rows)
    st = np.zeros((len(rows), w))
    a = np.zeros((len(rows), w))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in OTTER_LEGEND:
                st[j, i], a[j, i] = OTTER_LEGEND[ch]
    if facing > 0:
        st, a = st[:, ::-1], a[:, ::-1]
    return st, a


# ---- the story, by pose (32 a loop)

CROUCH, SLIDE, DIVE, SWIM, SURFACE, AWAY, ENTER = 5, (6, 8), 8, (9, 15), (15, 17), (17, 21), (22, 28)
REST_F = 0.79                              # where on the log the otter lies


def rest_place(art):
    x, y = log_point(art, REST_F)
    return int(round(x)) - 1, int(round(y)) - 3


def otter_state(art, p):
    """The otters at pose p: a list of (sprite, x of its left, row of its top, under water 0..1)."""
    rx, ry = rest_place(art)
    st = []
    if p < CROUCH or p >= ENTER[1]:
        st.append(('rest', rx, ry, 0.0))
    elif p == CROUCH:
        st.append(('crouch', rx - 1, ry + 1, 0.0))
    elif SLIDE[0] <= p < SLIDE[1]:
        x, y = log_point(art, REST_F + 0.10 * (p - SLIDE[0] + 1))
        st.append(('slide', int(round(x)) - 1, int(round(y)) - 2, 0.0))
    elif p == DIVE:
        x, y = log_point(art, 1.0)
        st.append(('dive', int(round(x)) - 3, int(round(y)), 0.0))
    elif SWIM[0] <= p < SWIM[1]:
        x, y = swim_path(art, p)
        st.append(('swim', x, y, 1.0))
    elif SURFACE[0] <= p < SURFACE[1] or AWAY[0] <= p < AWAY[1]:
        x, y = swim_path(art, p)
        st.append(('surface', x, y, 0.0))
    if ENTER[0] <= p < ENTER[1]:
        frac = (p - ENTER[0] + 1) / (ENTER[1] - ENTER[0])
        x, y = log_point(art, -0.12 + (REST_F + 0.12) * frac)
        st.append(('lope_a' if p % 2 == 0 else 'lope_b', int(round(x)) - 1, int(round(y)) - 2, 0.0))
    return st


def swim_path(art, p):
    """The otter's way under the water and away: from the log's tip down and left over the sand, up to the surface,
    then downstream toward us and out past the near edge. (x of the sprite's left, row of its top)."""
    x0, y0 = log_point(art, 1.0)
    x0, y0 = int(round(x0)), int(round(y0))
    steps = [(-6, 3), (-8, 4), (-10, 5), (-12, 6), (-14, 7), (-15, 8),
             (-16, 9), (-16, 9),
             (-17, 11), (-18, 13), (-19, 16), (-20, 20)]
    q = min(len(steps) - 1, max(0, p - SWIM[0]))
    dx, dy = steps[q]
    if not art:
        dy = int(round(dy * 0.8))
    return x0 + dx, y0 + dy


def otter_colour(step, under):
    c = ramp('fl_ichetucknee_otter', step)
    if under > 0:
        wc, _ = water(0.30)
        c = mix(c, wc, 0.40 * under)
    return c


def draw_otters(im, art, p, layer):
    """Paint the otters: layer 'under' the parts in the water (blended with it), 'over' the parts on the log or
    above the surface."""
    for name, x, y, under in otter_state(art, p):
        st, a = otter_grid(name, -1)
        h, w = a.shape
        for j in range(h):
            for i in range(w):
                if a[j, i] <= 0:
                    continue
                u = under
                if name == 'dive':
                    u = 0.8 if (i < 4 and j >= 2) else 0.0
                if name == 'surface' and j == 2:
                    u = 0.8
                if (layer == 'under') != (u > 0.5):
                    continue
                put(im, x + i, y + j, otter_colour(st[j, i], u), a[j, i])


def ring_at(im, cx, cy, q, fade_over=5.0):
    """A flat ring of ripple spreading from (cx, cy), a pixel a pose, fading: a single pale crest, no dark
    trough."""
    r = 2.4 + 1.3 * q
    fade = max(0.0, 1 - q / fade_over)
    for yy in range(int(cy - r) - 2, int(cy + r) + 3):
        for xx in range(int(cx - r) - 2, int(cx + r) + 3):
            d = math.hypot(xx + 0.5 - cx, (yy + 0.5 - cy) / 0.42)
            crest = max(0.0, 1 - abs(d - r) / 0.9)
            if crest > 0.25:
                put(im, xx, yy, '#DDF8F0', 0.85 * crest * fade)


def splashes(im, art, p, water_mask):
    """The dive's ring at the log's tip, the surfacing ring, and the small V behind the swimming head: on the
    water only."""
    tmp = im.copy()
    if DIVE <= p < DIVE + 5:
        x, y = log_point(art, 1.0)
        ring_at(tmp, x - 2.0, y + 2.5, p - DIVE)
    if SURFACE[0] <= p < SURFACE[0] + 5:
        x0, y0 = swim_path(art, SURFACE[0])
        ring_at(tmp, x0 + 1.5, y0 + 1.0, p - SURFACE[0])
    if AWAY[0] <= p < AWAY[1]:
        x, y = swim_path(art, p)
        for k in (1, 2, 3):
            put(tmp, x + 3 + k, y - k // 2, '#EAFBF4', 0.5 - 0.1 * k)
            put(tmp, x + 3 + k, y + 2 + k // 2, '#EAFBF4', 0.45 - 0.1 * k)
    im[:] = lerp(im, tmp, water_mask)


# ---- one pose

_STILL = {}


def river_mask(art):
    m = np.zeros((N, N))
    H = LAY[art]['H']
    for y in range(int(H), N):
        l, r = edges(art, y)
        m[y] = (XX[y] + 0.5 >= l) & (XX[y] + 0.5 <= r)
    return m


def depth_map(art):
    """How deep the river is under each pixel: shallow at its edges, a sandy run in the middle, deeper on the
    outside of each bend, and looking deeper toward the far reach, where we see it at a low angle."""
    d = np.zeros((N, N))
    b = np.zeros((N, N))
    H = LAY[art]['H']
    for y in range(int(H), N):
        cx, hw = course(art, y)
        u = np.clip((XX[y] + 0.5 - cx) / max(hw, 0.6), -1.2, 1.2)
        v = max(0.0, vpos(art, y))
        rim = np.sqrt(np.clip(1 - u * u, 0, 1))
        b[y] = np.clip(u * bend(art, y) * 1.6, 0, 1) * rim
        d[y] = 0.26 * rim + 0.30 * b[y] + 0.45 * (1 - v) ** 2.5 + 0.05 * (vn(XX[y], y * 2, 6.0, 3) - 0.5)
    return np.clip(d, 0.06, 1.0), b


def sand_floor(art):
    """The white sand bottom: soft ripples across the current, with cream and buff patches."""
    X, Y, v = persp(art)
    ripple = 0.5 + 0.5 * np.sin(Y * 1.1 + 2.5 * vn(X, Y, 6.0, 51))
    s = 8.6 + 0.7 * (ripple - 0.5) + 0.9 * (vn(X, Y, 5.0, 52) - 0.5)
    return ramp_img('fl_sand', s)


def layer(lo, hi):
    """(colour, coverage) of what was painted alike over black and over white."""
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    return lo / np.maximum(mask, 1e-6)[..., None], mask


def still(art):
    if art in _STILL:
        return _STILL[art]
    H = LAY[art]['H']
    back = np.zeros((N, N, 3))
    for y in range(N):
        back[y, :] = arr(sky_colour(art, y))
    interior(back, art)
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        bank_ground(im, art)
        for fx, fy, w, fl, lean in TRUNKS[art]:
            if fy <= 50:
                trunk(im, fx, fy, w, fl, lean, art)
        draw_log(im, art)
    front, mask = layer(lo, hi)
    # nearer than the log and the otters: the near trunks, the knees and the canopy
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        for fx, fy, w, fl, lean in TRUNKS[art]:
            if fy > 50:
                trunk(im, fx, fy, w, fl, lean, art)
        knees(im, art)
        canopy(im, art)
    near_c, near_m = layer(lo, hi)
    # how much the water mirrors the trees: toward the far reach, and in a dark band under each bank
    refl = np.zeros((N, N))
    for y in range(int(H), N):
        v = max(0.0, vpos(art, y))
        l, r = edges(art, y)
        under = np.exp(-np.minimum(np.abs(XX[y] + 0.5 - l), np.abs(XX[y] + 0.5 - r)) / (0.8 + 1.6 * v))
        refl[y] = np.clip(0.75 * (1 - v) ** 3 + 0.40 * under, 0, 0.85)
    depth, bendm = depth_map(art)
    _STILL[art] = dict(back=back, front=front, mask=mask, river=river_mask(art), depth=depth, bend=bendm,
                       floor=sand_floor(art), refl=refl, shafts=shafts(art), near=near_c, near_mask=near_m)
    return _STILL[art]


def frame_at(p, art):
    S = still(art)
    H = LAY[art]['H']
    depth, rm = S['depth'], S['river']
    # light on the river bed: shade under the canopy, the sun's dapples, the shafts where they land
    lit = np.clip(0.60 + 0.40 * dapple(art, p) + 0.5 * S['shafts'], 0, 1.2)
    floor = S['floor'] * (0.50 + 0.50 * lit)[..., None]
    floor = lerp(floor, floor * arr('#FFF0C0') / 255.0, np.clip(lit - 0.7, 0, 1))
    gc, gv = eelgrass(art, p)
    # the otter's shadow on the sand while it swims under
    shadow = np.zeros((N, N))
    for name, x, y, under in otter_state(art, p):
        if under > 0:
            st, a = otter_grid(name, -1)
            for j in range(a.shape[0]):
                for i in range(a.shape[1]):
                    yy, xx = y + j + 2, x + i + 1
                    if a[j, i] > 0 and 0 <= yy < N and 0 <= xx < N:
                        shadow[yy, xx] = 0.30
    floor = floor * (1 - shadow)[..., None]
    im = S['back'].copy()
    deep_c = ramp_img('fl_ichetucknee_bend', 5.0 - 3.0 * S['bend'] - 1.5 * np.clip(depth - 0.45, 0, 1))
    rc_bank = arr(ramp('fl_cypress', 2.4))
    cx_far = _course_x(0.0)
    for y in range(int(H), N):
        v = max(0.0, vpos(art, y))
        for x in range(N):
            if rm[y, x] <= 0:
                continue
            wc, wa = water(depth[y, x])
            wc = arr(wc)
            wc = wc + (deep_c[y, x] - wc) * min(1.0, 1.5 * S['bend'][y, x])
            f = floor[y, x]
            if gv[y, x] > 0:
                f = gc[y, x] * (0.70 + 0.30 * lit[y, x])
                wa *= 0.35
            c = f + (wc - f) * wa
            # the trees mirrored: the far reach's gold-green glow far off, the dark banks along the edges
            g = math.exp(-((x + 0.5 - cx_far) / 9.0) ** 2) * (1 - v)
            rc = rc_bank + (arr(ramp('fl_ichetucknee_haze', 5.0)) - rc_bank) * g
            c = c + (rc - c) * S['refl'][y, x] * (1 - 0.3 * min(1.0, lit[y, x]))
            im[y, x] = im[y, x] + (c - im[y, x]) * rm[y, x]
    caus = caustic(art, p) * np.exp(-2.4 * depth) * np.clip((lit - 0.6) * 2.5, 0, 1) * (1 - gv) * (1 - 2 * shadow)
    im = lerp(im, arr('#F6FFF0'), 0.42 * np.clip(caus, 0, 1) * rm * (1 - S['refl']))
    draw_otters(im, art, p, 'under')
    leaves(im, art, p)
    splashes(im, art, p, rm)
    im = im + (S['front'] - im) * S['mask'][..., None]
    draw_otters(im, art, p, 'over')
    im = im + (S['near'] - im) * S['near_mask'][..., None]
    moss(im, art, p)
    im = lerp(im, arr('#FFF2C0'), S['shafts'] * 0.42 * (1 - 0.4 * rm))
    return im


# two leaves drift downstream: (start pose, offset across -1..1)
LEAVES = [(3, -0.50), (27, -0.35)]


def leaves(im, art, p):
    """A fallen leaf or two floating downstream on the surface: a small gold-brown fleck, carried along the river's
    course from the far reach toward us, faster as it nears."""
    H = LAY[art]['H']
    for start, off in LEAVES:
        t = ((p - start) % BEATS) / BEATS
        y = H + 3 + (N - H - 2) * t ** 1.2
        cx, hw = course(art, y)
        xi, yi = int(round(cx + off * hw)), int(round(y))
        v = vpos(art, y)
        put(im, xi, yi, '#B8782E', 0.5 + 0.5 * min(1.0, v * 2))
        if v > 0.45:
            put(im, xi + 1, yi, '#E0A850', 0.9)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)} | {sky_colour(True, y) for y in range(0, 16)}
    keep |= {otter_colour(OTTER_LEGEND[k][0], 0) for k in 'HMcLB'}              # the small otter keeps its tones
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
