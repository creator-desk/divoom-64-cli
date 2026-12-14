"""breezing-up: Breezing Up, in Artists III: Summer Light.

After Winslow Homer, Breezing Up (A Fair Wind) (1873-76), drawn by us from the painting's
composition: never copied, traced or sampled.

The picture. A small catboat runs to the right across a fresh breeze, seen broadside from a
little behind. She heels hard to the left: her one big gaff sail, a great pale tan-white shape,
leans over the water, its gaff angling up from the mast well below the masthead, its boom angling
down past the stern until its end almost touches the waves. The hull is dark green-grey with a
light gunwale; her bow lifts, cuts the chop and throws up white spray. A man in a dark hat sits
at the stern with the tiller; two boys sit on the high side leaning out, one in a blue shirt and
one in a red; a third lies in the bow. The water is green and slate, broken into short choppy
strokes with white crests. Over it a bright, pale sky with white clouds, a band of dark cloud
low on the horizon, a schooner small on the horizon at the right, and a gull.

Homer's handling, in pixels: clear crisp light and bold simple shapes, no outlines; the sail in
two or three broad tones, the waves as short strokes in three tones with white crests.

Face and art. The art version has the full composition, the sail high in the sky. On the face
the boat is smaller and lower, its sail lower in proportion, so that nothing rises above row 28
beside the clock, which stands with the date on the still pale sky in deep blue and madder.

The loop, 48 frames at 200 ms. The chop rolls past from right to left on the shared three-frame
beat (step()); the boat changes pose only on the beat's first frame (pose()), sixteen poses a
loop. Frame 0 is the painting: heeled over, spray at the bow. After a quiet start the boat rises
on a swell, the boys lean out a little further and the sail fills; the bow comes down and slaps
into a wave, throwing up a soft white burst of spray that hangs and falls; the sail eases, and
the boat settles back where it began. The far schooner and the gull move slowly.

How the boat is drawn. Every part of it is a shape in the boat's own coordinates (the mast foot
at 0, 0, art pixels, y down), placed by Place.frame_of() for a version and a pose and rendered at
four samples a pixel each way (Layer), so that the leaning spars and the sail's edges stay
smooth as she rocks. The people are drawn pixel by pixel, at two sizes, and placed on her
gunwale.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, near_calm, ease, rgb  # noqa: E402

SLUG = 'breezing-up'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 9, 15, 21, 24, 27, 30, 36)
META = {"title": "Breezing Up", "category": "creative",
        "description": "After Winslow Homer, Breezing Up (A Fair Wind) (1873-76). A catboat heels in a "
                       "fresh breeze with a man at the tiller and three boys aboard; she rises on a swell, "
                       "the sail fills and the bow throws up a burst of spray as the chop rolls by. "
                       "#winslowhomer #sailing #pixelart"}

pk.register_ramps({
    'pt_breeze_sky': pk.make_ramp(['#4E7CAA', '#7CA2C8', '#A6C2DA', '#CCDCE4', '#ECF0EC']),
    'pt_breeze_sea': pk.make_ramp(['#14282A', '#223E3C', '#34584E', '#527662', '#7E9A84', '#B8CCBA',
                                   '#F2F6EE']),
    'pt_breeze_sail': pk.make_ramp(['#5E5446', '#968A70', '#C4B694', '#E2D6B8', '#F4ECD8', '#FFFAEE']),
    'pt_breeze_cloud': pk.make_ramp(['#46505C', '#646E78', '#8E98A0', '#C2C8CA', '#F4F2EA']),
})
SKY, SEA, SAIL, CLOUD = 'pt_breeze_sky', 'pt_breeze_sea', 'pt_breeze_sail', 'pt_breeze_cloud'
HULL, HULL_LIT, HULL_LOW = '#2C3E36', '#3E5448', '#1E2C28'
GUNWALE, GUNWALE_LOW = '#E2DAC0', '#A8A08A'
TRANSOM, RUDDER = '#46584E', '#22302A'
SPAR, SPAR_LIT = '#7A5A3A', '#A8845A'
FOAM, FOAM_LOW = '#F6F8F2', '#C6D4CC'
GULL = '#FAFAF4'

SS = 4                                           # samples a pixel, each way
GRID = (np.arange(N * SS) + 0.5) / SS - 0.5      # sample centres; a pixel's centre is its index
GX, GY = np.meshgrid(GRID, GRID)


def step(k):
    """The shared three-frame beat: two frames that may change, then one that holds. 0..31."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = step(FRAMES - 1) + 1


# ---- the boat's poses: one for each beat's first frame, sixteen a loop

# (rise in px, up is negative; pitch in degrees, bow up positive; extra heel in degrees;
#  the sail's fill 0-1; the boys' lean 0-1)
POSES = [
    (0, 0.0, 0.0, 0.0, 0.0),
    (0, 0.0, 0.0, 0.0, 0.0),
    (0, 0.0, 0.0, 0.0, 0.0),
    (0, 0.8, 0.0, 0.0, 0.0),        # the swell lifts the bow
    (-1, 1.6, 0.5, 0.3, 0.0),
    (-1, 1.6, 1.0, 0.7, 1.0),       # on its top: the gust, the boys lean out
    (-1, 0.6, 1.8, 1.0, 1.0),       # the sail full
    (0, -1.2, 1.8, 1.0, 1.0),       # the bow comes down into the wave: the slap
    (1, -1.6, 1.4, 1.0, 1.0),
    (1, -0.6, 1.0, 0.7, 1.0),
    (0, 0.0, 0.5, 0.3, 0.0),        # the sail eases, the boys sit back
    (0, 0.4, 0.0, 0.0, 0.0),
    (0, 0.0, 0.0, 0.0, 0.0),
    (0, 0.0, 0.0, 0.0, 0.0),
    (0, 0.0, 0.0, 0.0, 0.0),
    (0, 0.0, 0.0, 0.0, 0.0),
]
SLAP = 7 * 3                        # the frame the bow meets the wave
REST_PITCH = 3.5                    # her bow rides a little high


def pose(k):
    return POSES[k // 3]


# ---- shapes, rendered at SS x SS samples a pixel

def inside(pts):
    """The samples inside a polygon of (x, y) corners."""
    m = np.zeros(GX.shape, bool)
    for (xa, ya), (xb, yb) in zip(pts, pts[1:] + pts[:1]):
        if ya == yb:
            continue
        cross = (ya > GY) != (yb > GY)
        m ^= cross & (GX < (xb - xa) * (GY - ya) / (yb - ya) + xa)
    return m


def bar(a, b, w):
    """The samples within w/2 of the segment a-b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((GX - a[0]) * dx + (GY - a[1]) * dy) / max(1e-9, dx * dx + dy * dy), 0, 1)
    return (GX - a[0] - t * dx) ** 2 + (GY - a[1] - t * dy) ** 2 <= (w / 2) ** 2


class Layer:
    """Colours and cover at sample level, brought down to pixels with soft but firm edges."""

    def __init__(self):
        self.c = np.zeros(GX.shape + (3,))
        self.a = np.zeros(GX.shape)

    def paint(self, mask, colour):
        if isinstance(colour, str):
            self.c[mask] = rgb(colour)
        else:
            self.c[mask] = colour[mask]
        self.a[mask] = 1.0

    def onto(self, img, firm=True):
        a = self.a.reshape(N, SS, N, SS).mean(axis=(1, 3))
        c = (self.c * self.a[..., None]).reshape(N, SS, N, SS, 3).sum(axis=(1, 3))
        c = c / np.maximum(1e-9, a[..., None] * SS * SS)
        if firm:            # Homer's crisp edges: a little coverage counts for less, most for all
            a = np.clip((a - 0.18) / 0.64, 0, 1)
        img[:] = img * (1 - a[..., None]) + c * a[..., None]


def tones(ramp, steps):
    """Colours of a ramp at an array of steps, as an (..., 3) array."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[ramp]], float)
    s = np.clip(np.asarray(steps, float), 0, len(r) - 1.0)
    i = np.minimum(len(r) - 2, s.astype(int))
    f = (s - i)[..., None]
    return r[i] * (1 - f) + r[i + 1] * f


def rot(p, deg):
    """Turn a point about the origin: positive turns its top to the left (a bow, at +x, up)."""
    a = math.radians(deg)
    return (p[0] * math.cos(a) + p[1] * math.sin(a), -p[0] * math.sin(a) + p[1] * math.cos(a))


# ---- where things are, per version

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.horizon, self.band = 37, 32
            self.o = (45.0, 44.0)               # the mast foot
            self.s, self.sx, self.sy = 1.0, 1.0, 1.0
            self.water = 50.8                   # the sea's surface along the hull
            self.schooner = (56, 36)
            self.gull = (50, 12, 9)
            self.clouds = [(54, 9, 9, 5.0, 1.0), (40, 5, 6, 3.4, 0.8), (63, 17, 6, 4.0, 0.9),
                           (6, 27, 6, 2.6, 0.7), (24, 28, 6, 2.2, 0.6)]
        else:
            self.horizon, self.band = 41, 36
            self.o = (43.0, 54.5)
            self.s, self.sx, self.sy = 0.8, 0.8, 0.68
            self.water = 59.4
            self.schooner = (57, 40)
            self.gull = (56, 12, 6)
            self.clouds = [(55, 5, 9, 3.6, 0.9), (6, 15, 7, 3.0, 0.7), (62, 29, 5, 2.6, 0.7)]

    def frame_of(self, ps):
        dy, pitch, heel, fill, lean = ps
        pitch += REST_PITCH
        centre = (-10.0, 3.0)

        def place(p, rig):
            if rig:
                p = rot(p, heel)
                q = (p[0] * self.sx, p[1] * self.sy)
            else:
                q = (p[0] * self.s, p[1] * self.s)
            c = (centre[0] * self.s, centre[1] * self.s)
            r = rot((q[0] - c[0], q[1] - c[1]), pitch)
            return (self.o[0] + c[0] + r[0], self.o[1] + c[1] + r[1] + dy)
        return place


# ---- the still ground: sky, clouds, the dark band, the horizon

def sky_ground(pl):
    img = np.zeros((N, N, 3))
    for y in range(pl.horizon):
        t = y / (pl.horizon - 1)
        for x in range(N):
            s = 3.4 + 5.0 * t ** 0.9 + 0.25 * (noise(x // 6, y // 3, 3) - 0.5)
            img[y, x] = tones(SKY, round(s * 3) / 3)
    # white clouds: round heaps with flat bases, in three broad tones: a sunlit top, the body,
    # and a grey-blue base; drawn at sample level so that their edges stay round
    for cx, cy, rx, ry, a in pl.clouds:
        dens = np.zeros(GX.shape)
        for j in range(6):
            ox = (j / 5.0 - 0.5) * rx * 1.6 + (noise(cx, j, 7) - 0.5) * 2
            r = ry * (0.7 + 0.5 * math.sin(math.pi * j / 5.0)) * (0.8 + 0.4 * noise(cy, j, 8))
            d = ((GX - cx - ox) ** 2 + (GY - cy + 0.6 * r) ** 2) / r ** 2
            dens = np.maximum(dens, a * np.clip(1.6 - d, 0, 1))
        body = (dens > 0.35) & (GY <= cy + 0.5 * ry)
        lift = np.roll(dens, 2 * SS, axis=0) > 0.35            # cloud two pixels above
        base = GY > cy + 0.5 * ry - 1.6
        st = np.where(lift, 9.3, 10.0)
        st = np.where(base, 8.2, st)
        cloud = Layer()
        cloud.paint(body, tones(CLOUD, st) * 0.9 + tones(SKY, 7.0) * 0.1)
        cloud.onto(img, firm=False)
    # a long band of dark cloud low on the horizon, gently heaped on top, streaked beneath
    for x in range(N):
        top = pl.band + 1.0 * math.sin(x / 11.0 + 1.3) + 0.8 * math.sin(x / 5.3 + 0.4)
        for y in range(math.floor(top), pl.horizon):
            t = (y - top) / max(1.0, pl.horizon - top)
            s = 3.3 - 0.9 * t + 0.5 * (noise((x + 3 * y) // 7, y, 5) - 0.5)
            c = tones(CLOUD, round(s * 2) / 2)
            if y == math.floor(top):
                frac = 1 - (top - math.floor(top))
                c = img[y, x] * (1 - 0.6 * frac) + tones(CLOUD, 4.6) * 0.6 * frac
            elif y == math.floor(top) + 1:
                c = tones(CLOUD, 4.2)
            img[y, x] = c
    return img


# ---- the sea: short choppy strokes in three tones and white crests, rolling right to left

def sea_layout(pl):
    """Each row's wavelength and phase: far rows short and slate, near ones long and green."""
    rows = {}
    for y in range(pl.horizon, N):
        t = (y - pl.horizon) / (N - 1 - pl.horizon)
        lam = (6.0 + 11.0 * t) * (0.85 + 0.3 * noise(y, 1, 5))
        rows[y] = (t, lam, noise(y, 2, 6))
    return rows


def warp(x, y):
    """A still, smooth wobble along a row, so that strokes are short and uneven."""
    i, f = divmod(x / 6.0, 1.0)
    a, b = noise(i, y, 9), noise(i + 1, y, 9)
    return 1.8 * (a + (b - a) * (3 - 2 * f) * f * f)


def sea(img, pl, rows, u):
    for y, (t, lam, ph) in rows.items():
        # rows of swell: a darker trough every few rows, wider apart towards us
        base = 4.3 - 0.7 * t + 0.4 * math.sin(2 * math.pi * (y - pl.horizon) ** 0.8 / 4.2)
        for x in range(N):
            s = (x + warp(x, y)) / lam + ph + 3 * u
            w = s % 1.0
            if y == pl.horizon:
                st = 2.2
            elif w < 0.4:
                st = base - 1.0
            elif w < 0.68:
                st = base
            else:
                st = base + 1.0 + 0.4 * t
                # crests whiten where the still swell of the sea runs high: they swell and fade
                env = 0.5 + 0.5 * math.sin(x / 6.1 + y / 1.7) * math.cos(x / 9.3 - y / 3.1 + 1)
                env = max(0.0, (env - 0.45) / 0.55) * min(1.0, 2.5 * t - 0.2)
                if w > 0.8 and env > 0 and lam * 0.2 >= 1.6:
                    st = base + 1.8 + 3.6 * round(env * 4) / 4
            if t < 0.2:            # the far water is darker, bluer and flatter
                st = 2.8 + (st - 2.8) * (0.3 + 3.5 * t)
            c = tones(SEA, st)
            if t < 0.3:
                c = c * (0.75 + 0.25 * t / 0.3) + np.array(rgb('#41566A'), float) * 0.25 * (1 - t / 0.3)
            img[y, x] = c


# ---- the boat, in its own coordinates: the mast foot at 0, 0, art pixels, y down

HULL_PTS = [(-30.0, 0.6), (-22, 0.2), (-12, -0.2), (-4, -0.8), (2, -1.6), (6.4, -2.6), (9.4, -3.6),
            (9.4, -1.0), (8.8, 2.0), (7.8, 5.0), (6.0, 9.0), (-29.0, 9.0)]
SHEER = HULL_PTS[:7]
TRANSOM_PTS = [(-30.0, 0.6), (-32.2, -0.6), (-31.6, 6.6), (-29.4, 7.8)]
RUDDER_PTS = [(-32.0, 0.0), (-33.8, 0.4), (-34.4, 8.6), (-31.8, 8.0)]
TILLER = [(-32.8, -1.6), (-25.6, -4.0)]

# the rig, already heeled over at rest
MAST = [(0.0, 0.0), (-12.6, -35.0)]
TACK, THROAT, PEAK, CLEW = (-1.6, -3.6), (-9.6, -26.4), (-31.0, -38.6), (-38.0, 2.6)


def dist(a, b):
    """Every sample's distance from the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    return np.abs((GX - a[0]) * dy - (GY - a[1]) * dx) / math.hypot(dx, dy)


def boat(img, pl, ps, u):
    """The sail and spars, the people, the hull: painted on img. Returns the bow's and the
    stern's places at the water."""
    place = pl.frame_of(ps)
    fill = ps[3]

    def hp(p):
        return place(p, False)

    def rp(p):
        return place(p, True)

    # the sail: the leech bellies out to the left, more as it fills
    tack, throat, peak, clew = rp(TACK), rp(THROAT), rp(PEAK), rp(CLEW)
    roach = (2.4 + 1.6 * fill) * pl.sx
    lx, ly = clew[0] - peak[0], clew[1] - peak[1]
    ln = math.hypot(lx, ly)
    nx, ny = ly / ln, -lx / ln
    if nx > 0:
        nx, ny = -nx, -ny
    leech = [(peak[0] + lx * i / 12 + nx * roach * math.sin(math.pi * i / 12),
              peak[1] + ly * i / 12 + ny * roach * math.sin(math.pi * i / 12)) for i in range(13)]
    m = inside([tack, throat] + leech)
    # where on the cloth each sample is: across (0 at the luff, 1 at the leech) and up
    d_luff, d_leech = dist(tack, throat), dist(peak, clew)
    across = d_luff / np.maximum(1e-6, d_luff + d_leech)
    d_foot, d_head = dist(clew, tack), dist(throat, peak)
    up = d_foot / np.maximum(1e-6, d_foot + d_head)
    # broad tones: the sunlit cloth, the shade towards the leech, a shaded strip along the foot
    st = np.full(GX.shape, 8.2)
    st = np.where(across > 0.6 - 0.1 * fill + 0.05 * np.sin(up * 7.0), 5.6, st)
    st = np.where(across > 0.9, 4.8, st)
    st = np.where(up < 0.09, 5.0, st)
    st = np.where((across > 0.08) & (across < 0.42 + 0.08 * fill) & (up > 0.18) & (up < 0.86),
                  9.2 + 0.6 * fill, st)
    # cloths sewn parallel to the leech: faint seams
    seam = np.abs(((across * 6.0) % 1.0) - 0.5) > 0.46
    st = np.where(seam & (st > 7.5), st - 0.5, st)
    sail = Layer()
    sail.paint(m, tones(SAIL, st))
    sail.onto(img)

    # spars: the gaff from the mast well below its top, the boom, then the mast
    spars = Layer()
    w = 1.25 if pl.art else 1.05
    spars.paint(bar(throat, peak, w), SPAR)
    spars.paint(bar(tack, clew, w + 0.2), SPAR)
    spars.paint(bar(rp(MAST[0]), rp(MAST[1]), w + 0.15), SPAR_LIT)
    spars.onto(img)

    people(img, pl, ps, hp)

    # the hull: the rudder and transom, the dark side, the light gunwale, the tiller
    wl = pl.water + 0.3 * np.sin(GX / 3.1 + 2 * math.pi * 3 * u)
    below = GY <= wl
    hull = Layer()
    hull.paint(inside([hp(p) for p in RUDDER_PTS]) & below, RUDDER)
    hull.paint(inside([hp(p) for p in TRANSOM_PTS]) & below, TRANSOM)
    side = inside([hp(p) for p in HULL_PTS]) & below
    bx, sx_ = hp((9, 0))[0], hp((-30, 0))[0]
    along = (GX - sx_) / max(1.0, bx - sx_)
    sheer = [hp(p) for p in SHEER]
    sheer_y = np.interp(GX, [p[0] for p in sheer], [p[1] for p in sheer])
    depth = GY - sheer_y
    colour = np.where((depth > 5.0 * pl.s)[..., None], np.array(rgb(HULL_LOW), float),
                      np.where(((along > 0.5) & (depth < 3.0 * pl.s))[..., None],
                               np.array(rgb(HULL_LIT), float), np.array(rgb(HULL), float)))
    hull.paint(side, colour)
    for a, b in zip(sheer, sheer[1:]):
        hull.paint(bar((a[0], a[1] + 0.4), (b[0], b[1] + 0.4), 1.1), GUNWALE)
    hull.paint(bar(hp(TRANSOM_PTS[0]), hp(TRANSOM_PTS[1]), 0.95), GUNWALE_LOW)
    hull.paint(bar(hp(TILLER[0]), hp(TILLER[1]), 0.95 if pl.art else 0.8), SPAR_LIT)
    hull.onto(img)
    return hp((9.4, 1.0)), hp((-31.0, 7.0))


# ---- the people: rows of letters, the bottom row's middle on the gunwale

SKIN, SKIN_LOW = '#D49468', '#9C6244'
INK = {'K': '#262220', 'k': '#3E3832', 'F': SKIN, 'f': SKIN_LOW,
       'H': '#4A3020', 'h': '#8A6438', 'C': '#3C3A34', 'c': '#26241F', 'L': '#5E574A',
       'B': '#3C62AC', 'b': '#26447E', 'E': '#6E92D0',
       'R': '#C23A2E', 'r': '#862420', 'Q': '#E4684E',
       'W': '#ECE6D4', 'w': '#ACA898', 'T': '#5A4836', 't': '#3A2E24',
       'M': '#4A4238', 'N': '#665A48', 'O': '#867860'}

BIG = {
    'man': ['..KKK..',
            '.KKKKKk',
            '..HFF..',
            '..HFf..',
            '.cCCL..',
            'cCCCCL.',
            'cCCCCL.',
            'cCCCCL.'],
    'blue': ['.HHH.',
             'HHHFF',
             '.HFFf',
             '..Ff.',
             '.bBBE',
             'bbBBE',
             'bbBBE',
             '.bBBE'],
    'red': ['.hhh.',
            'hhhFF',
            '.hFFf',
            '..Ff.',
            '.rRRQ',
            'rrRRQ',
            'rrRRQ',
            '.rRRQ'],
    'bow': ['......HH.',
            'tTTWWWWFF',
            '.tTwwwW..'],
}
SMALL = {
    'man': ['.KKk',
            '.HF.',
            'MNNO',
            'MNNO'],
    'blue': ['.HH.',
             '.HF.',
             'bBE.',
             'bBE.'],
    'red': ['.hh.',
            '.hF.',
            'rRQ.',
            'rRQ.'],
    'bow': ['...HH',
            'tWWWF'],
}
# where each sits on the hull, and how far it leans out at rest and further in the gust
SEATS = {'man': (-24.5, 0.8, 0.0, 0.0), 'blue': (-15.5, 0.4, 1.6, 1.0), 'red': (-9.0, 0.1, 1.6, 1.0),
         'bow': (4.0, -2.6, 0.0, 0.0)}


def sprite_at(img, rows, cx, base, lean):
    """Draw rows with the bottom row's middle at (cx, base); a lean of 1 moves the top a pixel right."""
    h = len(rows)
    for j, row in enumerate(rows):
        y = base - (h - 1 - j)
        shift = math.floor(lean * (h - 1 - j) / max(1, h - 1) + 0.5)
        x0 = cx - len(row) // 2 + shift
        for i, ch in enumerate(row):
            if ch in INK and 0 <= x0 + i < N and 0 <= y < N:
                img[y, x0 + i] = rgb(INK[ch])


def people(img, pl, ps, hp):
    kit = BIG if pl.art else SMALL
    for who in ('man', 'red', 'blue', 'bow'):
        x, y, rest, more = SEATS[who]
        px, py = hp((x, y))
        lift = 1 if pl.art or who == 'bow' else 2       # the small figures sit higher, to show
        sprite_at(img, kit[who], math.floor(px + 0.5), math.floor(py + 0.5) - lift, rest + more * ps[4])
    if not pl.art:
        return
    # the man's arm reaches back to the tiller
    hx, hy = hp(TILLER[1])
    sx, sy = hp((-26.0, -4.6))
    for q in pk.line(math.floor(sx + 0.5), math.floor(sy + 0.5), math.floor(hx + 0.5), math.floor(hy + 0.5)):
        img[q[1], q[0]] = rgb(INK['c'])
    img[math.floor(hy + 0.5), math.floor(hx + 0.5)] = rgb(SKIN_LOW)


# ---- spray, foam, the schooner and the gull

def spray(img, pl, bow, k):
    """A soft white field of spray at the bow: always a little, and once a loop a burst that rises
    forward, hangs and falls."""
    s = pl.s
    yy, xx = np.mgrid[0:N, 0:N].astype(float)
    dens = np.zeros((N, N))
    bx, by = bow
    for dx, dy, r, a in ((0.6, 0.0, 1.6, 0.9), (2.2, -1.4, 1.5, 0.7), (3.6, -2.6, 1.3, 0.5),
                         (1.6, 1.6, 1.7, 0.9), (-2.0, 1.8, 1.4, 0.6), (4.6, 0.6, 1.2, 0.45)):
        d = ((xx - bx - dx * s) ** 2 + (yy - by - dy * s) ** 2) / (r * s) ** 2
        dens = np.maximum(dens, a * np.exp(-d))
    t = (step(k) - step(SLAP)) / 10.0
    if 0 <= t <= 1.0:
        for i in range(12):
            vx = (-1.0 + 6.0 * noise(i, 1, 13)) * s
            vy = -(10.0 + 9.0 * noise(i, 2, 13)) * s
            tt = min(t, 0.9) * 1.25
            x = bx + vx * tt - 2.0 * s * tt * tt
            y = by + 1.0 * s + vy * tt + 8.0 * s * tt * tt
            r = (1.4 + 2.0 * t + 0.6 * noise(i, 3, 13)) * s + 0.3
            a = ease(t / 0.15) * (1 - ease((t - 0.5) / 0.5))
            d = ((xx - x) ** 2 + (yy - y) ** 2) / r ** 2
            dens = np.maximum(dens, a * np.exp(-d))
    dens = np.round(np.clip(dens * 1.15, 0, 1) * 6) / 6
    col = np.where((yy < by - 1)[..., None], np.array(rgb(FOAM), float),
                   np.array(rgb(FOAM_LOW), float) * 0.4 + np.array(rgb(FOAM), float) * 0.6)
    a = dens[..., None]
    img[:] = img * (1 - a) + col * a


def foam(img, pl, stern):
    """White water off the stern."""
    sx, sy = stern
    n = int(9 * pl.s) + 3
    for i in range(n):
        x = math.floor(sx - 1 - i)
        y = math.floor(pl.water + 0.5 + 0.4 * i / 3)
        if 0 <= x < N and 0 <= y < N:
            a = 0.55 * (1 - i / n)
            img[y, x] = img[y, x] * (1 - a) + np.array(rgb(FOAM_LOW), float) * a


def schooner(img, pl, b):
    """Two masts of grey-white sail on a dark hull, small against the dark band."""
    x0, base = pl.schooner
    x0 += 1 if 4 <= b < 12 else 0
    rows = (['..p..p.',
             '.pP.pP.',
             '.pP.pP.',
             'ppP.pPp',
             '.ddddd.'] if pl.art else
            ['.p.p.',
             'pP.pP',
             '.ddd.'])
    legend = {'p': '#C8CCC8', 'P': '#E8E8E0', 'd': '#2E3A3E'}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                y = base - (len(rows) - 1 - j)
                img[y, x0 + i] = img[y, x0 + i] * 0.2 + np.array(rgb(legend[ch]), float) * 0.8


def gull(img, pl, b):
    """One gull hanging on the wind, drifting a little and back."""
    x0, y0, w = pl.gull
    dx = round(math.sin(2 * math.pi * b / 16) * (1.6 if pl.art else 1.0))
    dy = round(math.cos(2 * math.pi * b / 16 + 0.6) * 0.8)
    rows = (['.WW...WW.',
             'W..W.W..W',
             '....W....'] if w == 9 else
            ['WW..WW',
             '..WW..'])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'W':
                img[y0 + j + dy, x0 + i + dx] = rgb(GULL)


# ---- the frame

PLACES = {art: Place(art) for art in (False, True)}
GROUND = {art: sky_ground(p) for art, p in PLACES.items()}
ROWS = {art: sea_layout(p) for art, p in PLACES.items()}


def picture(k, art):
    pl = PLACES[art]
    u = step(k) / BEATS
    img = GROUND[art].copy()
    schooner(img, pl, k // 3)
    gull(img, pl, k // 3)
    sea(img, pl, ROWS[art], u)
    bow, stern = boat(img, pl, pose(k), u)
    foam(img, pl, stern)
    spray(img, pl, bow, k)
    q = np.clip(np.round(img), 0, 255).astype(int)
    return {(x, y): '#%02X%02X%02X' % tuple(q[y, x]) for y in range(N) for x in range(N)}


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face nothing beside the clock changes: it keeps frame 0's pixels there."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='light', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, (0, 24, 27))
    pk.finish(problems, code)
