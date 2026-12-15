"""dry-tortugas: Dry Tortugas, from the Florida series.

The picture. A bright late afternoon seventy miles west of Key West, seen from the air at a slant. Fort Jefferson, a
huge six-sided fort of brick, all but covers its own low island. The low sun comes from the left: the left and front
walls glow rose and ochre, the right one lies in violet shade, and the left walls lay their shadow on the green parade
ground inside. Along the walls run two loose rows of casemate arches, set by hand and unevenly, so that they hint at
the openings instead of drawing a grid. A round bastion stands at each corner, with the small black iron harbour light
on the right-hand one. Round the walls lie the moat and its own low brick wall; on the right are a pale beach, a clump
of scrub and a narrow wooden dock. The island sits in turquoise shallows with darker patches of seagrass and coral,
which drop into sapphire, and the open sea runs flat to a thin band of low cloud. No people, no flags, no lettering.

Something alive. Five sooty terns, dark above and white below, circle the island as one loose flock. The net of sunlight
drifts over the shallows, the moat glints, a white sail works a few pixels out and back beyond the fort, and once a
loop a band of warmer light creeps along the brick from left to right.

The loop. 48 frames at 200 ms, on the series' shared beat of three frames: two may change and the third holds, so
there are 32 poses. Frame 0 has one tern over the parade ground and the others over the water, none on the brick. One
bird wheels in over the back wall, across the grass and out again; the rest go right round the island, past the left
shore and along the near water, then back small and pale over the far sea. At most one is over brick at a time, and
only for a step or two. The terns are hand-drawn sprites 5 to 7 px wide, placed by whole pixels and never rotated, and
they keep clear of the harbour light, where their wings would make a cross.

How it is drawn. The fort is a plan (hexagon()) raised to one height and projected, so every wall, shadow and arch
comes from the same view. The island's lines run to a row well above the sea's horizon (vy in VIEW), which keeps the
six sides even; with one shared horizon the near walls splay and hide the rest.

The face. The horizon is lower, at row 29, so the clock and the date stand on still blue sky, and the terns and the
sail keep below it. Ramps: the series' fl_ ramps (listed in manatee_spring.py), and this picture's fl_tortugas_ ramps:
brick, grass, reef, cloud and tern.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'dry-tortugas'
FRAMES, SPEED = 48, 200
META = {"title": "Dry Tortugas", "category": "nature",
        "description": "Fort Jefferson's brick hexagon fills its island in a turquoise sea, seen from the air in low "
                       "sun, with sooty terns wheeling over its walls. #florida #nationalpark #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

# ---- the Florida series' ramps this picture uses, as in manatee_spring.py

pk.register_ramps({
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    'fl_aqua': pk.make_ramp(['#061E5C', '#0A3888', '#0C5CA8', '#0E86B8', '#14ACC0', '#3ECAC6', '#86E2D4',
                             '#CCF6EA']),
    'fl_sand': pk.make_ramp(['#5C5246', '#887A64', '#B4A284', '#D4C4A2', '#E8DCBE', '#F6EED8', '#FFFBF0']),
    'fl_palm': pk.make_ramp(['#0A1A14', '#132E20', '#1E462C', '#2E623A', '#467E48', '#66A05C', '#98C47E']),
    'fl_bark': pk.make_ramp(['#1E1612', '#3A2C24', '#5C4A3C', '#7E6A58', '#A08C78', '#C2B2A0', '#E0D6C8']),
})

# ---- this picture's materials

pk.register_ramps({
    # the fort's brick: deep violet in shade, rose, warm ochre in the low sun, a pale gold where the light creeps
    'fl_tortugas_brick': pk.make_ramp(['#2E1A3C', '#54284A', '#863E50', '#B85E50', '#DC8458', '#F4AE74', '#FFD8A4']),
    # the grass of the parade ground: blue-green shade to a sunlit yellow-green
    'fl_tortugas_grass': pk.make_ramp(['#123A34', '#1F5A3C', '#3C7E42', '#6CA24C', '#A2C45E', '#D2E08A']),
    # coral heads and seagrass through clear water
    'fl_tortugas_reef': pk.make_ramp(['#0A3C5C', '#0E566C', '#1A7478', '#4A8C7C', '#8CA07C']),
    # the low cloud on the horizon: lilac-blue underneath, cream on the sunny side
    'fl_tortugas_cloud': pk.make_ramp(['#7AA4DC', '#A6C4EA', '#D2DCF0', '#F6EADF', '#FFF6E4']),
    # the terns: dark slate above, white below
    'fl_tortugas_tern': pk.make_ramp(['#14142A', '#2A2C4C', '#6E7C9C', '#C8D6E2', '#FFFFFF']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
FIRST = 11                            # the pose frame 0 shows: one tern over the grass, the others over the water

YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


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


# ---- the view. The ground is measured in fort-sizes from the fort's middle: gx to the right, gy toward us.
# hy: the horizon's row; cx, cy: the panel place of the fort's middle; s: pixels to a unit there; f: the eye's
# distance from the panel in pixels (the larger, the flatter the island lies); vy: the row the island's own lines run
# to, well above the horizon, so that the fort keeps its six even sides instead of splaying toward us

VIEW = {True: dict(hy=13, vy=-14, cx=29.5, cy=37.0, s=20.8, f=98.0),
        False: dict(hy=29, vy=2, cx=29.5, cy=47.5, s=19.0, f=94.0)}
WALL = 0.335                          # the walls' height, in the same units


def place(art, gx, gy, h=0.0):
    """The panel place of the ground point (gx, gy), h above it."""
    V = VIEW[art]
    zc = V['f'] / V['s']
    eye = (V['cy'] - V['vy']) / V['s']
    z = zc - gy
    return V['cx'] + V['f'] * gx / z, V['vy'] + V['f'] * (eye - h) / z


def ground(art, x, y):
    """The ground point each panel point below the horizon looks at."""
    V = VIEW[art]
    zc = V['f'] / V['s']
    eye = (V['cy'] - V['vy']) / V['s']
    z = V['f'] * eye / np.maximum(y - V['vy'], 0.02)
    return (x - V['cx']) * z / V['f'], zc - z


# ---- the fort's plan: a hexagon a little longer than it is deep, turned a few degrees so that no wall is level

TURN = math.radians(9)


def corner(k, r=1.0):
    a = math.radians(60 * k)
    x, y = 1.06 * r * math.cos(a), 1.0 * r * math.sin(a)
    return x * math.cos(TURN) - y * math.sin(TURN), x * math.sin(TURN) + y * math.cos(TURN)


# corners in order round the fort: 0 right, 1 front right, 2 front left, 3 left, 4 back left, 5 back right
def hexagon(r):
    return [corner(k, r) for k in range(6)]


def hex_dist(gx, gy, r=1.0):
    """How far outside the hexagon of size r each ground point is (negative inside)."""
    c = hexagon(r)
    d = np.full(np.shape(gx), -9.0)
    for k in range(6):
        (x0, y0), (x1, y1) = c[k], c[(k + 1) % 6]
        ln = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / ln, -(x1 - x0) / ln
        d = np.maximum(d, (gx - x0) * nx + (gy - y0) * ny)
    return d


SUN = (-0.82, 0.57)                   # toward the low sun: on the left and a little behind us


def facing(k):
    """How squarely wall k (from corner k to the next) faces the sun from outside, -1..1."""
    (x0, y0), (x1, y1) = corner(k), corner(k + 1)
    ln = math.hypot(x1 - x0, y1 - y0)
    return ((y1 - y0) * SUN[0] - (x1 - x0) * SUN[1]) / ln


# ---- polygons at 8 times the panel's size, brought down with crisp edges

SS = 8


class Layer:
    def __init__(self):
        self.im = Image.new('RGBA', (N * SS, N * SS), (0, 0, 0, 0))
        self.dr = ImageDraw.Draw(self.im)
        self.sun = Image.new('L', (N * SS, N * SS), 0)         # where the low sun falls on brick
        self.sd = ImageDraw.Draw(self.sun)

    def poly(self, pts, colour, sunlit=0.0):
        self.sd.polygon([(x * SS, y * SS) for x, y in pts], fill=int(255 * sunlit))
        self.dr.polygon([(x * SS, y * SS) for x, y in pts], fill=tuple(int(round(c)) for c in arr(colour)) + (255,))

    def done(self, lo=0.22, hi=0.72):
        a = np.asarray(self.im, float)
        al = a[..., 3:] / 255.0
        col = (a[..., :3] * al).reshape(N, SS, N, SS, 3).sum(axis=(1, 3))
        cov = al.reshape(N, SS, N, SS, 1).sum(axis=(1, 3))
        sun = np.asarray(self.sun, float).reshape(N, SS, N, SS).mean(axis=(1, 3)) / 255.0
        return col / np.maximum(cov, 1e-6), np.clip((cov[..., 0] / SS / SS - lo) / (hi - lo), 0, 1), sun


# ---- sky

def sky_stops(art):
    """A deep clear blue behind the clock and the date, paling low down to a warm haze."""
    if art:
        return [(0, ramp('fl_sky', 2.0)), (5, ramp('fl_sky', 3.1)), (9, ramp('fl_sky', 4.9)),
                (12, ramp('fl_sky', 7.6)), (63, ramp('fl_sky', 7.6))]
    return [(0, ramp('fl_sky', 1.8)), (8, ramp('fl_sky', 2.2)), (16, ramp('fl_sky', 2.6)), (24, ramp('fl_sky', 3.1)),
            (28, ramp('fl_sky', 6.6)), (63, ramp('fl_sky', 6.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# the cloud in four flat tones, kept exact by the colour fit
CLOUD_TONES = [ramp('fl_tortugas_cloud', q) for q in (2.8, 4.6, 6.6, 9.2)]


def clouds(im, art):
    """A thin band of low cloud along the horizon: long, flat, uneven, its tops lit on the left."""
    hy = VIEW[art]['hy']
    for x in range(N):
        n = float(vn(x, 0, 9.0, 31)) * 0.65 + float(vn(x, 0, 3.6, 32)) * 0.35
        h = (4.6 if art else 3.4) * max(0.0, n - 0.22) / 0.6
        slope = float(vn(x + 1.5, 0, 3.6, 32)) - float(vn(x - 1.5, 0, 3.6, 32))
        for r in range(1, 6):
            a = min(1.0, max(0.0, h - r + 1))
            if a <= 0:
                break
            s = 3.4 + 1.5 * r + 3.0 * slope + (2.0 if h - r < 1 else 0)
            tone = CLOUD_TONES[int(min(3, max(0, round((s - 3.0) / 2.2))))]
            im[hy - r, x] = arr(mix(sky_colour(art, hy - r), tone, (0.5 if a < 0.6 else 1.0)))


# ---- sea and island

MOAT, RIM = 0.17, 0.235               # the moat's width outside the walls, and the outer edge of its low wall


def land(gx, gy):
    """How far inland each ground point is (positive on the sand): a ragged shelf of beach that hugs the moat wall,
    wide on the right and in front on the right, pinched to nothing on the left."""
    ang = np.arctan2(gy, gx)
    reach = -0.05 + 0.44 * np.exp(-((ang - 0.25) / 0.60) ** 2) + 0.10 * np.exp(-((ang - 2.3) / 0.35) ** 2) \
        + 0.16 * np.exp(-((ang + 1.1) / 0.5) ** 2)
    reach = reach + 0.16 * (vn(gx, gy, 0.42, 5) - 0.5)
    return reach + RIM - 0.06 - hex_dist(gx, gy)


def sea_depth(gx, gy, down):
    """How deep the sea is at each ground point, 0 (the water's edge) .. 1 (the open sea). down:
    how many rows below the horizon it shows."""
    off = -land(gx, gy)
    wob = vn(gx, gy, 0.9, 8) - 0.5 + 0.5 * (vn(gx, gy, 0.4, 9) - 0.5)
    d = 0.20 + 0.70 * sstep((off + 0.45 * wob) / 0.95)
    d = d + 0.45 * (1 - sstep((down - 2.0 + 7.0 * wob) / 9.0))        # toward the horizon: the open sea
    for bx, by, rx, ry, amp in ((-1.55, 0.55, 0.50, 0.20, 0.30), (1.75, -0.55, 0.60, 0.22, 0.28),
                                (0.55, 1.40, 0.60, 0.12, 0.16)):
        q = np.hypot((gx - bx + 0.5 * wob) / rx, (gy - by + 0.4 * wob) / ry)
        d = d - amp * (1 - sstep((q - 0.3) / 0.9))
    return np.clip(d, 0.04, 1)


def reef(gx, gy, off):
    """Dark patches of seagrass and coral in the shallows, 0..1."""
    n = vn(gx * 0.8, gy * 1.2, 0.34, 14) * 0.65 + vn(gx, gy, 0.15, 15) * 0.35
    return sstep((n - 0.565) / 0.08) * sstep((off - 0.10) / 0.12) * (1 - sstep((off - 1.0) / 0.5))


WAVES = [((0.83, 0.31), 1, 0.0, 5.6), ((-0.42, 0.81), -1, 1.7, 7.0), ((0.21, -0.88), 1, 3.1, 8.4)]


def shimmer(gx, gy, p):
    """The sun's slow net of light at pose p, 0..1: three ripples, each travelling one wavelength a loop."""
    X, Y = gx * 13.0, gy * 13.0
    wx, wy = 3.2 * (vn(X, Y, 5.0, 11) - 0.5), 3.2 * (vn(X, Y, 5.0, 12) - 0.5)
    total = 0.0
    for (ux, uy), dirn, ph, wave in WAVES:
        k = 2 * math.pi / wave
        total = total + np.sin(k * (ux * (X + wx) + uy * (Y + wy)) + ph + dirn * 2 * math.pi * p / BEATS)
    return np.round(np.exp(-(total / 0.6) ** 2) * 4) / 4


GS = 4


def ground_image(art):
    """The sea, the beach, the moat and its low wall, before their moving light: (colour, where the net of light
    plays, where the moat lies)."""
    hy = VIEW[art]['hy']
    o = (np.arange(N * GS) + 0.5) / GS
    px, py = np.meshgrid(o, o)
    gx, gy = ground(art, px, py)
    far = py <= hy
    gx, gy = np.where(far, 0, np.clip(gx, -60, 60)), np.where(far, -50, np.clip(gy, -60, 9))
    inland = land(gx, gy)
    d = sea_depth(gx, gy, py - hy)
    im = ramp_img('fl_aqua', 8.7 - 7.4 * d ** 0.85)
    g = reef(gx, gy, -inland)
    im = lerp(im, ramp_img('fl_tortugas_reef', 3.0 + 4.5 * vn(gx, gy, 0.12, 22)), 0.72 * g)
    net = np.clip(1.15 - 1.5 * d, 0, 1) * (1 - 0.6 * g)
    # the wet edge and the beach, a little scrub on its widest part
    im = lerp(im, arr('#F4FFF4'), 0.75 * np.exp(-((inland + 0.025) / 0.03) ** 2))
    sand = ramp_img('fl_sand', 7.6 + 1.6 * (vn(gx, gy, 0.3, 24) - 0.4))
    on = inland > 0
    im = np.where(on[..., None], sand, im)
    scrub = on & (vn(gx, gy, 0.2, 26) > 0.56) & (inland > 0.10) & (gx > 0.4)
    im = np.where(scrub[..., None], ramp_img('fl_tortugas_grass', 3.4 + 3 * vn(gx, gy, 0.1, 27)), im)
    net = np.where(on, 0, net)
    # the fort's long shadow, away from the sun, across the moat and the beach
    sh = np.zeros_like(gx)
    for t in np.linspace(0, 1, 9):
        sh = np.maximum(sh, hex_dist(gx + SUN[0] * 0.46 * t, gy + SUN[1] * 0.46 * t) < 0)
    # the moat between the fort's walls and its own low brick wall
    hd = hex_dist(gx, gy)
    moat = (hd > -0.05) & (hd < MOAT)
    rim = (hd >= MOAT) & (hd < RIM)
    im = np.where(moat[..., None], ramp_img('fl_aqua', np.full(gx.shape, 5.4)), im)
    im = np.where(rim[..., None], ramp_img('fl_tortugas_brick', np.where(gx < 0.9, 6.9, 5.6)), im)
    net = np.where(rim | moat, 0, net)
    im = lerp(im, arr(ramp('fl_tortugas_brick', 3.4)), 0.45 * moat * (1 - sstep((hd - 0.02) / 0.07)))   # brick mirrored
    im = im * (1 - 0.42 * sh[..., None] * np.where(far, 0, 1)[..., None] * np.array([1.0, 0.8, 0.5]))

    def down(a):
        return a.reshape((N, GS, N, GS) + a.shape[2:]).mean(axis=(1, 3))
    return down(im), down(net * (1 - 0.6 * sh)), down(moat.astype(float)), down(sh.astype(float))


# ---- the fort

THICK = 0.80                          # the inner edge of the walls' broad top, as a share of the plan


def outer_step(k):
    """The brick's step on the outside of wall k: three clear tones, warm in the sun and violet in the shade."""
    f = facing(k)
    return 2.5 + 0.5 * f if f < 0 else 3.6 + 3.6 * f


def bastion(layer, art, k):
    """The bastion at corner k: a small five-sided tower standing out from the walls, a little higher than they are."""
    cx, cy = corner(k, 0.99)
    r, top = 0.125, WALL * 1.08
    n = 10
    ring = [(cx + r * math.cos(2 * math.pi * (i + 0.5) / n), cy + r * math.sin(2 * math.pi * (i + 0.5) / n))
            for i in range(n)]
    for i in range(n):
        (x0, y0), (x1, y1) = ring[i], ring[(i + 1) % n]
        nx, ny = (x0 + x1) / 2 - cx, (y0 + y1) / 2 - cy
        if ny <= -0.01:
            continue
        f = (nx * SUN[0] + ny * SUN[1]) / math.hypot(nx, ny)
        s = 2.2 + 0.5 * f if f < 0 else 3.4 + 4.4 * f
        layer.poly([place(art, x0, y0), place(art, x1, y1), place(art, x1, y1, top), place(art, x0, y0, top)],
                   ramp('fl_tortugas_brick', s), max(0.0, f))
    layer.poly([place(art, x, y, top) for x, y in ring], ramp('fl_tortugas_brick', 8.3))


def fort(art):
    """The whole fort as one layer: the parade ground, the far walls' inner sides, the broad top of the walls, the
    near walls' outer sides and the bastions."""
    L = Layer()
    inner, outer = hexagon(THICK), hexagon(1.0)
    L.poly([place(art, *c) for c in inner], ramp('fl_tortugas_grass', 6.6))
    # the left walls' shadow on the grass
    from_left = []
    for t in np.linspace(0, 1, 2):
        from_left.append([(x - SUN[0] * 0.42 * t, y - SUN[1] * 0.42 * t) for x, y in (inner[2], inner[3], inner[4])])
    for i in range(2):
        a0, a1 = from_left[0][i], from_left[0][i + 1]
        b0, b1 = from_left[1][i], from_left[1][i + 1]
        L.poly([place(art, *q) for q in (a0, a1, b1, b0)], ramp('fl_tortugas_grass', 3.2))
    # the inner sides of the far walls
    for k in (3, 4, 5):
        (x0, y0), (x1, y1) = inner[k], inner[(k + 1) % 6]
        f = -facing(k)
        s = 2.6 if f < 0.05 else 3.4 + 3.4 * f
        L.poly([place(art, x0, y0), place(art, x1, y1), place(art, x1, y1, WALL), place(art, x0, y0, WALL)],
               ramp('fl_tortugas_brick', s), max(0.0, f) ** 0.5)
    # the far bastions, then the walls' broad top
    for k in (4, 5):
        bastion(L, art, k)
    for k in range(6):
        q = [outer[k], outer[(k + 1) % 6], inner[(k + 1) % 6], inner[k]]
        L.poly([place(art, x, y, WALL) for x, y in q], ramp('fl_tortugas_brick', 7.6 if k in (2, 3, 4) else 7.2))
    for k in (0, 3):
        bastion(L, art, k)
    for k in (0, 2, 1):
        (x0, y0), (x1, y1) = outer[k], outer[(k + 1) % 6]
        L.poly([place(art, x0, y0), place(art, x1, y1), place(art, x1, y1, WALL), place(art, x0, y0, WALL)],
               ramp('fl_tortugas_brick', outer_step(k)), max(0.0, facing(k)) ** 0.5)
    for k in (1, 2):
        bastion(L, art, k)
    return L.done()


# The casemate arches, hinted: along each wall, (how far along it, which tier: 'u' a tall opening under the parapet,
# 'l' a low gun port near the foot, how much darker than the wall). Set by hand, unevenly: openings in a regular grid
# would read as a barcode or a spreadsheet.
ARCHES = {
    ('out', 1): [(0.15, 'u', .9), (0.27, 'u', 1.0), (0.38, 'u', .8), (0.53, 'u', 1.0), (0.64, 'u', .9),
                 (0.78, 'u', 1.0), (0.21, 'l', .9), (0.33, 'l', .7), (0.59, 'l', .9), (0.71, 'l', .8)],
    ('out', 0): [(0.22, 'u', .8), (0.38, 'u', .9), (0.56, 'u', .7), (0.72, 'u', .8), (0.30, 'l', .7), (0.64, 'l', .6)],
    ('out', 2): [(0.55, 'u', .8)],
    ('in', 4): [(0.22, 'u', .8), (0.36, 'u', 1.0), (0.50, 'u', .8), (0.66, 'u', 1.0), (0.80, 'u', .7)],
    ('in', 5): [(0.30, 'u', .8), (0.52, 'u', .9), (0.74, 'u', .7)],
    ('in', 3): [(0.35, 'u', .6), (0.62, 'u', .6)],
}


def arches(im, art):
    for (side, k), holes in ARCHES.items():
        ring = hexagon(1.0 if side == 'out' else THICK)
        (x0, y0), (x1, y1) = ring[k], ring[(k + 1) % 6]
        s = outer_step(k) if side == 'out' else (2.6 if -facing(k) < 0.05 else 3.4 - 3.4 * facing(k))
        for t, tier, a in holes:
            gx, gy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            x, top = place(art, gx, gy, WALL)
            foot = place(art, gx, gy)[1]
            x, top, foot = int(x), int(round(top)), int(round(foot))
            c = ramp('fl_tortugas_brick', max(0.4, s - 2.7))
            if tier == 'u':
                first = top + (2 if side == 'out' else 1)
                put(im, x, first, c, 0.75 * a)
                put(im, x, first + 1, c, a)
            else:
                put(im, x, foot - 3, c, 0.55 * a)
                put(im, x, foot - 2, c, 0.85 * a)


LIGHTHOUSE = ['KK', 'yg', 'mK', 'mK', 'mK', 'mKK']


def lighthouse_at(art):
    """The tower's panel column, its top row and its foot's."""
    x, y = place(art, *corner(0, 0.99), WALL * 1.08)
    return int(round(x)), int(round(y)) - len(LIGHTHOUSE) + 1, int(round(y))


def lighthouse(im, art):
    """The small black iron harbour light on the right-hand bastion: two pixels wide, its left side catching the sun."""
    x, y, _ = lighthouse_at(art)
    x -= 1
    key = {'K': '#16162A', 'm': '#5C5468', 'y': '#FFE6B0', 'g': '#8C8494'}
    for j, row in enumerate(LIGHTHOUSE):
        for i, ch in enumerate(row):
            put(im, x + i, y + j, key[ch])


def parade(im, art):
    """On the parade ground: grass worn pale in soft patches, and a few dark round trees with their shadows."""
    S = np.arange(N) + 0.5
    gx, gy = ground(art, *np.meshgrid(S, S))
    worn = sstep((vn(gx, gy, 0.34, 71) - 0.52) / 0.2) * (hex_dist(gx, gy, THICK) < -0.05)
    green = (im[..., 1] > im[..., 0] + 14) & (im[..., 1] > im[..., 2] + 10)
    im[:] = lerp(im, arr(ramp('fl_tortugas_grass', 8.6)), 0.42 * worn * green)
    for gx, gy in ((-0.28, -0.22), (0.12, -0.38), (0.40, -0.10)):
        x, y = (int(round(c)) for c in place(art, gx, gy))
        put(im, x + 2, y, ramp('fl_tortugas_grass', 3.6))
        for dx, dy, s in ((0, 0, 2.0), (1, 0, 1.4), (0, -1, 4.4), (1, -1, 2.6)):
            put(im, x + dx, y + dy, ramp('fl_tortugas_grass', s))


def dock(im, art):
    """A narrow wooden dock from the right-hand beach out into the shallows, its shadow on the water."""
    (x0, y0), (x1, y1) = place(art, 1.06, 0.70), place(art, 1.56, 1.16)
    for n, (x, y) in enumerate(pk.line(x0, y0, x1, y1)):
        put(im, x, y, ramp('fl_bark', 9.4 if n % 3 else 8.6))
        put(im, x, y + 1, ramp('fl_bark', 2.4), 0.65)


# ---- the sail far out: one, standing off the fort's right shoulder. It works a few pixels to the left, comes about
# and works back, a pixel every second or third pose

SAIL = ['..W..', '.wWW.', '.wWW.', 'wwWWW', '.hhh.']
SAIL_X, SAIL_REACH = 57, 5


def sail_at(p):
    """(the sail's left column, whether it is on its way back) at pose p."""
    p = p % BEATS
    if p < 15:
        return SAIL_X - int(p * SAIL_REACH / 14.0 + 0.5), False
    if p < 17:
        return SAIL_X - SAIL_REACH, True
    return SAIL_X - SAIL_REACH + int(min(13, p - 17) * SAIL_REACH / 13.0 + 0.5), p < 31


def draw_sail(im, art, p):
    y = VIEW[art]['hy'] + 1
    key = {'W': '#FFFDF4', 'w': '#9DBBE0', 'h': '#3A4A7C'}
    x, back = sail_at(p)
    for j, row in enumerate(SAIL):
        for i, ch in enumerate(row[::-1] if back else row):
            if ch in key:
                put(im, x + i, y - 1 + j, key[ch])


# ---- the terns

# Hand-drawn, never rotated: dark slate wings a pixel thick (K) and one white pixel of body (W). 'glide' and 'beat' are
# level, 'down' and 'up' bank along a falling or a rising path. Larger birds, or near-black ones, read as cracks and
# barbed wire on the brick.
TERNS = {
    'near': {'glide': ['.KK.KK.',
                       'K..W..K'],
             'beat': ['KK...KK',
                      '..KWK..'],
             'down': ['KK.....',
                      '..KWK..',
                      '.....KK'],
             'up': ['.....KK',
                    '..KWK..',
                    'KK.....']},
    'mid': {'glide': ['KK.KK',
                      '..W..'],
            'beat': ['K...K',
                     '.KWK.'],
            # over the grass the wingtips droop: raised, they would smile beneath the two round trees
            'bowed': ['.K.K.',
                      'K.W.K'],
            'down': ['KK...',
                     '..WKK'],
            'up': ['...KK',
                   'KKW..']},
}
TERNS['far'] = TERNS['mid']
WHITE = ('fl_tortugas_tern', 9.4)
# over bright water, sand and grass the wings are dark slate; over the sapphire, which would hide them, pale
WING = {'near': ('fl_tortugas_tern', 2.1), 'mid': ('fl_tortugas_tern', 2.1), 'far': ('fl_tortugas_tern', 5.0)}

# Two ways round, as (pose, x, y) on the panel. 'round' circles the whole island: over the far sea to the left, down
# past the left shore, along the near water to the right and up again. 'court' cuts across the fort: along the far
# sea, in over the back wall, across the green parade ground, out again and away beyond the right edge. It crosses each
# wall in a step or two, where the wall is narrowest. Both keep clear of the harbour light and the sail.
WAYS = {
    True: {'round': [(0, 67, 22), (2, 57, 21), (3, 48, 18), (8, 22, 15), (12, 1, 19), (14, 1, 29), (16, 1, 40),
                     (18, 2, 51), (20, 10, 57), (23, 27, 58), (27, 47, 59), (30, 61, 56), (31, 70, 48)],
           'court': [(0, 67, 22), (2, 57, 21), (3, 48, 18), (8, 22, 16), (11, 7, 20), (12, 8, 21), (13, 13, 21),
                     (14, 18, 27), (15, 25, 31), (16, 27, 32), (17, 29, 36), (18, 38, 32), (19, 42, 26), (20, 46, 20),
                     (21, 54, 20), (22, 61, 21), (23, 68, 22)]},
    False: {'round': [(0, 67, 37), (2, 58, 37), (3, 48, 31), (8, 22, 30), (12, 2, 34), (14, 3, 41), (16, 3, 49),
                      (18, 3, 57), (19, 4, 70), (28, 70, 70), (29, 68, 47), (30, 62, 43), (31, 64, 42)],
            'court': [(0, 67, 37), (2, 58, 37), (3, 48, 31), (8, 22, 30), (11, 6, 34), (12, 8, 36), (13, 13, 33),
                      (14, 19, 38), (15, 26, 42), (16, 28, 43), (17, 30, 46), (18, 38, 42), (19, 42, 37), (20, 46, 32),
                      (21, 56, 37), (22, 63, 38), (23, 70, 39)]},
}
# each bird: its way, how far along it is (in poses) at pose 0, and how much lower than the way it flies
FLOCK = {True: [('court', 5, 0), ('round', 10, -1), ('round', 13, 1), ('round', 2, 0), ('round', 26, 1)],
         False: [('court', 5, 0), ('round', 3, 0), ('round', 7, 0), ('round', 19, 0), ('round', 29, 0)]}


def on_way(way, t):
    """The place (x, y) at pose t along a closed way."""
    t = t % BEATS
    keys = way + [(BEATS,) + way[0][1:]]
    for (t0, x0, y0), (t1, x1, y1) in zip(keys, keys[1:]):
        if t <= t1:
            u = (t - t0) / (t1 - t0)
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    return keys[-1][1:]


def flock(art, p):
    """Each tern at pose p: (x, y, size, pose, mirrored)."""
    luma = _STILL[art]['ground']
    out = []
    for n, (name, start, low) in enumerate(FLOCK[art]):
        x, y = on_way(WAYS[art][name], p + start)
        x1, y1 = on_way(WAYS[art][name], p + start + 1)
        dx, dy = x1 - x, y1 - y
        x, y = int(round(x)), int(round(y + low))
        here = luma[min(N - 1, max(0, y)), max(0, x - 2):x + 3]
        dark = here.size > 0 and here.mean() < 92
        size = 'far' if dark else 'near' if art and y > 50 else 'mid'
        pose = ('glide', 'beat')[(p // 2 + n) % 2]
        if abs(dy) > 0.55 * abs(dx):
            pose = 'down' if dy > 0 else 'up'
        if name == 'court' and 14 <= (p + start) % BEATS <= 18:
            size, pose = 'mid', 'bowed'
        out.append((x, y, size, pose, dx < 0))
    return out


def draw_terns(im, art, p):
    for x, y, size, pose, flip in flock(art, p):
        for q, ch in tern_pixels(x, y, size, pose, flip):
            put(im, *q, ramp(*(WHITE if ch == 'W' else WING[size])))


def tern_pixels(x, y, size, pose, flip):
    rows = TERNS[size][pose]
    w = len(rows[0])
    return [((x - w // 2 + (w - 1 - i if flip else i), y - 1 + j), ch)
            for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.']


# ---- the moat's glints and the low sun creeping along the brick


def moat_glints(S, p):
    """Short dashes of light on the moat, each up once a loop, in an order that runs round the fort."""
    dash = _hash(np.floor(XX / 2 + YY * 1.5), YY, 61)
    phase = (np.arctan2(S['gy'], S['gx']) / (2 * math.pi) + 0.25 * _hash(np.floor(XX / 2 + YY * 1.5), YY, 62)) % 1.0
    u = (p / BEATS - phase) % 1.0
    return np.where((dash > 0.55) & (u < 0.3), 0.5 - 0.5 * np.cos(2 * math.pi * u / 0.3), 0.0) * (S['moat'] > 0.6)


def creep(p):
    """How much of the low sun's extra warmth each column of brick has at pose p: one soft band, left to right."""
    u = np.clip((p - 5.0 - XX * 0.22) / 9.0, 0, 1)
    return 0.5 - 0.5 * np.cos(2 * math.pi * u)


# ---- one pose

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    im, net, moat, sh = ground_image(art)
    hy = VIEW[art]['hy']
    for y in range(hy):
        im[y] = arr(sky_colour(art, y))
    clouds(im, art)
    dock(im, art)
    col, cov, sun = fort(art)
    parade(col, art)
    arches(col, art)
    o = np.arange(N) + 0.5
    gx, gy = ground(art, *np.meshgrid(o, o))
    gx, gy = np.clip(gx, -60, 60), np.clip(gy, -60, 9)
    whole = im + (col - im) * cov[..., None]
    _STILL[art] = dict(ground=whole @ np.array([0.299, 0.587, 0.114]),
                       im=im, net=net, moat=moat, col=col, cov=cov, sun=sun * (cov > 0.5), gx=gx, gy=gy)
    return _STILL[art]


def frame_at(p, art):
    S = still(art)
    im = S['im'].copy()
    light = shimmer(S['gx'], S['gy'], p) * S['net']
    im = lerp(im, arr('#EAFFF4'), 0.42 * light)
    im = lerp(im, arr('#E8FFF6'), 0.6 * moat_glints(S, p))
    draw_sail(im, art, p)
    brick = lerp(S['col'], S['col'] * 0.5 + 0.5 * arr('#FFD894'), 0.62 * S['sun'] * creep(p))
    im = im + (brick - im) * S['cov'][..., None]
    lighthouse(im, art)
    draw_terns(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[(beat(k) + FIRST) % BEATS] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'island')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    keep |= {hexc(c) for a in (True, False) for c in film(a)[0][VIEW[a]['hy'] - 4:VIEW[a]['hy']].reshape(-1, 3)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'afternoon': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
