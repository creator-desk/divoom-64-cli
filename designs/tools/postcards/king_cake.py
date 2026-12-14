"""king-cake: King Cake, a design of the place series Louisiana (first shown 2027-02-08).

The picture. A sunny kitchen on a carnival-season morning. A big braided ring cake sits on a
white platter on a wooden table: golden-brown braid, thick white icing running down its sides
in drips, and bold bands of purple, green and gold sanding sugar in turn round the ring. One
slice is cut out of its front right, so the cut face shows cream crumb and a streak of
cinnamon, and the slice itself sits on a small plate beside it, its cut face to us and a little
gold bean just showing in its crumb. A cup of cafe au lait steams at the back left, in a cypress
green cup. Behind, a tall window
with green louvred shutters lets in warm gold morning light, a fern hangs in it, and a tabby
cat sits on the sill in profile, watching the slice.

The hidden charm. The library's holiday designs leave out religious figures, so the charm
here is a plain gold bean, an older custom, and no figure of any kind.

The loop, 48 frames at 200 ms (9.6 s), on the shared three-frame beat: things change on two
frames of each three and hold on the third. The cat sits (frame 0); from frame 9 it leans in
toward the slice, stretches to sniff it, half lifts a paw, thinks better of it and sits back,
its tail curling, and is still again from frame 36. The coffee steams all the time. A cloud
passing outside dims the sunlight on the table and the cake from frame 24 and lets it warm
again by frame 45; while the sun is full, a few grains of sugar catch it, one at a time.

The face. The clock sits on the plain gold wall; the window is at the right edge, its frame
and the fern still; the cat sits below row 28 and the steam rises in the left columns. The art
version swags three strands of plain carnival beads across the wall, adds a little shelf with a
jar of red beans, a jar of rice and a pot of basil, and lets the cloud dim the window too.

Drawing. The cake, the slice and the plates are one height field, ray-marched at 4x and taken
down to pixels by the majority material, so the braid, the drips and the cut face come out of
the model, lit by the window's sun from the back right. The cat is a set of hand-drawn sprites,
never rotated, moved on the beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, shade, smoothstep, stops_colour, vnoise  # noqa: E402

SLUG = 'king-cake'
META = {"title": "King Cake", "category": "everyday",
        "description": "A braided king cake sugared purple, green and gold waits on a sunny kitchen table "
                       "with one slice cut, and the cat on the windowsill can hardly bear it. "
                       "#louisiana #kingcake #pixelart"}

pk.register_ramps({
    # the braid, golden brown
    'la_kc_crust':  pk.make_ramp(['#4A2018', '#8A4224', '#C67634', '#E8A450', '#FFD890']),
    # white icing: lilac in shade, cream in the sun
    'la_kc_icing':  pk.make_ramp(['#6E5C8C', '#A898C0', '#DCD0DC', '#F8EEE6', '#FFFFF6']),
    # sanding sugar in carnival's three colours
    'la_kc_purple': pk.make_ramp(['#280C40', '#4C1874', '#7C2CAC', '#AA5CD8', '#DCB0F4']),
    'la_kc_green':  pk.make_ramp(['#0A3020', '#105A30', '#209440', '#5CC452', '#BCEC88']),
    'la_kc_gold':   pk.make_ramp(['#5A300C', '#A06A0C', '#E2AE1C', '#FFD848', '#FFF4AC']),
    # the crumb and its cinnamon swirl
    'la_kc_crumb':  pk.make_ramp(['#7A4A34', '#B88660', '#E2BC88', '#F4DAAC', '#FFF2D4']),
    'la_kc_cinn':   pk.make_ramp(['#3A140C', '#5E2414', '#86401E', '#A85E30', '#CC8450']),
    # the kitchen table, warm red-brown wood
    'la_kc_table':  pk.make_ramp(['#2A1420', '#542430', '#8A4234', '#BC6E44', '#E8A868']),
    # china: lilac in shade, warm white in the sun
    'la_kc_china':  pk.make_ramp(['#5A4C78', '#8E84B0', '#C8C0D8', '#F0EAEA', '#FFFDF6']),
    # cypress-green shutters and the fern
    'la_kc_shutter': pk.make_ramp(['#10261C', '#1E4230', '#326444', '#548C5C', '#90BC88']),
    # a grey-brown tabby
    'la_kc_tabby':  pk.make_ramp(['#241C22', '#463A3A', '#6E5E56', '#9A8874', '#CCBCA2']),
})

# the wall behind the clock, warm humid gold plaster, rows 0..38
WALL = [(0, '#ECC488'), (14, '#F0CE96'), (30, '#F2D49E'), (38, '#E2B67E')]
# the morning through the window
PANE = [(4, '#F6C47A'), (16, '#FBD794'), (28, '#FFE6B0'), (36, '#FFEEC4')]

TABLE_TOP = 40          # the table's back edge, just under the sill
MARCH_TOP = 34          # the first row the cake can reach
WIN_X = 47              # the window frame's left column
CX, CY = 25.0, 51.5     # where the ring's centre meets the table, on the panel
SQ = 0.55               # depth squash: a world unit toward us is about half a row down
R, W, HC = 12.5, 7.0, 5.2          # the ring's middle radius, half width, height
PLATE = 22.0
PHI1, PHI2 = math.radians(26), math.radians(64)    # the cut, at the front right
SPLATE = (31.0, 5.0, 7.5)                          # the small plate: centre and radius
SLICE_ROT = math.radians(-30)                     # the slice turned to show its cut face
_MID = (PHI1 + PHI2) / 2 + SLICE_ROT
SLICE_AT = (SPLATE[0] - R * math.cos(_MID), SPLATE[1] - R * math.sin(_MID))   # and set on its plate
LIGHT = np.array([0.55, 0.72, -0.42])
LIGHT = LIGHT / np.linalg.norm(LIGHT)
SS = 4                  # ray-marching samples a pixel, each way
ZB = (TABLE_TOP - CY) / SQ     # the table's back edge, in depth


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


def beat(k):
    """The shared three-frame beat: the frame whose state frame k shows (the third holds)."""
    return k - 1 if k % 3 == 2 else k


# ---- the cake as a height field

def ring_h(X, Z):
    """Height of the braided ring (cut) at world points; 0 off it. Also its angle and across."""
    r = np.hypot(X, Z)
    phi = np.arctan2(Z, X)
    d = r - R
    zeta = d / W
    inside = np.abs(zeta) < 1
    base = HC * np.sqrt(np.clip(1 - zeta ** 2, 0, 1)) ** 0.8
    braid = 1 + 0.09 * np.sin(phi * 15 + 2.2 * zeta) + 0.05 * np.sin(phi * 15 - 2.6 * zeta + 1.3)
    h = np.where(inside, base * braid, 0.0)
    return h, phi, zeta


def in_cut(phi):
    return (phi >= PHI1) & (phi <= PHI2)


def slice_local(X, Z):
    """World points into the slice's own frame (the ring's, before it was lifted out)."""
    x, z = X - SLICE_AT[0], Z - SLICE_AT[1]
    c, s = math.cos(-SLICE_ROT), math.sin(-SLICE_ROT)
    return x * c - z * s, x * s + z * c


def heights(X, Z):
    """Every solid's height at world points, and which it is: 1 cake, 2 slice, 3 platter,
    4 small plate, 0 table."""
    h, phi, zeta = ring_h(X, Z)
    h = np.where(in_cut(phi), 0.0, h)
    lx, lz = slice_local(X, Z)
    hs, sphi, _ = ring_h(lx, lz)
    hs = np.where(in_cut(sphi), hs, 0.0)
    rp = np.hypot(X, Z)
    hp = np.where(rp < PLATE, np.where(rp > PLATE - 2.2, 0.75, 0.45), 0.0)
    sx, sz, sr = SPLATE
    rq = np.hypot(X - sx, Z - sz)
    hq = np.where(rq < sr, np.where(rq > sr - 1.6, 0.7, 0.42), 0.0)
    H = np.maximum.reduce([h, hs, hp, hq])
    who = np.select([H == h, H == hs, H == hp, H == hq], [1, 2, 3, 4], 0)
    who = np.where(H <= 0, 0, who)
    return H, who


def march():
    """Ray-march the table, plates and cake at SS x SS samples a pixel. Returns arrays (SS*N)^2:
    hit X, Y, Z and which solid, for every sample below the table's back edge."""
    n = N * SS
    sy, sx = np.mgrid[MARCH_TOP * SS:n, 0:n]
    sx = (sx + 0.5) / SS
    sy = (sy + 0.5) / SS
    X = sx - CX
    hitZ = np.full(sx.shape, np.nan)
    hitY = np.zeros(sx.shape)
    who = np.full(sx.shape, -1)
    todo = np.ones(sx.shape, bool)
    # along the ray toward us Z grows and Y with it: Y = CY + SQ * Z - sy
    Zs = np.arange(30.0, -30.0, -0.06)
    for Z in Zs:
        Y = CY + SQ * Z - sy
        if not todo.any():
            break
        H, wh = heights(X, np.full(X.shape, Z))
        hit = todo & (Y <= H) & ((wh != 0) | (Z >= ZB))
        hitZ[hit] = Z
        hitY[hit] = Y[hit]
        who[hit] = wh[hit]
        todo &= ~hit
    return X, hitY, hitZ, who


def shadowed(X, Y, Z):
    """1 where the sun toward the back right is blocked by the cake, the slice or a plate rim."""
    out = np.zeros(X.shape)
    for s in np.arange(0.5, 16, 0.5):
        px, py, pz = X + s * LIGHT[0], Y + s * LIGHT[1], Z + s * LIGHT[2]
        H, _ = heights(px, pz)
        out = np.maximum(out, (py < H - 0.15).astype(float))
    return out


def normal(X, Z, local=False):
    e = 0.25
    f = (lambda a, b: ring_h(*slice_local(a, b))[0]) if local else (lambda a, b: ring_h(a, b)[0])
    dx = (f(X + e, Z) - f(X - e, Z)) / (2 * e)
    dz = (f(X, Z + e) - f(X, Z - e)) / (2 * e)
    n = np.stack([-dx, np.ones(X.shape), -dz], -1)
    return n / np.linalg.norm(n, axis=-1, keepdims=True)


def drip(phi, outer=True):
    """How far down the side the icing runs at angle phi, 0..1 of the way from the crest:
    tongues of unlike length round the ring."""
    k = 19 if outer else 11
    seg = np.floor((phi + math.pi) / (2 * math.pi) * k)
    u = (phi + math.pi) / (2 * math.pi) * k - seg

    def rnd(salt):
        return np.abs(np.modf(np.sin(seg * 12.9898 + salt + (7 if outer else 3)) * 43758.5453)[0])
    length, width, centre = rnd(1.0), 0.14 + 0.3 * rnd(2.0), 0.3 + 0.4 * rnd(3.0)
    tongue = np.clip(1 - np.abs(u - centre) / width, 0, 1) ** 0.5
    if outer:
        return 0.6 + (0.12 + 0.3 * length) * tongue
    return 0.5 + 0.35 * tongue * length


SUGARS = ('la_kc_purple', 'la_kc_green', 'la_kc_gold')


def sugar_of(phi):
    """Which sugar at angle phi: nine bands round the ring, purple, green, gold in turn, their
    edges a little uneven (never ragged: a lone grain of another colour reads as an eye)."""
    u = (phi + math.pi + 0.05 * np.sin(phi * 7)) / (2 * math.pi) * 9 + 0.875
    return np.floor(u).astype(int) % 3


def classify():
    """The cake scene, one record a pixel below the table's back edge:
    {(x, y): (kind, ramp, base step, sun gain, solid)}. kind: table, china, crust, icing, sugar,
    crumb, cinnamon; solid as heights() numbers them."""
    X, Y, Z, who = march()
    valid = ~np.isnan(Z)
    Z = np.where(valid, Z, -40.0)
    shade_ = shadowed(X, Y, Z)
    kind = np.full(X.shape, '', dtype=object)
    ramp = np.full(X.shape, '', dtype=object)
    base = np.zeros(X.shape)
    gain = np.zeros(X.shape)
    # table: lit by the window's sun except in shadows, and more toward the window
    sunny = np.clip((X + 14) / 30, 0.25, 1)
    t = who == 0
    kind[t], ramp[t] = 'table', 'la_kc_table'
    plank = (Z + 40) % 7.0
    grain = 0.35 * np.sin(X * 0.9 + np.floor((Z + 40) / 7.0) * 2.1)
    base[t] = (4.2 + grain - 1.6 * (plank < 0.7))[t]
    gain[t] = (2.6 * sunny * (1 - shade_))[t]
    for w_ in (3, 4):                            # the platter and the small plate
        p = who == w_
        if w_ == 3:
            rr = np.hypot(X, Z)
            rim = rr > PLATE - 2.2
        else:
            rr = np.hypot(X - SPLATE[0], Z - SPLATE[1])
            rim = rr > SPLATE[2] - 1.6
        front = Y < 0.3                          # the lip seen below the rim
        kind[p], ramp[p] = 'china', 'la_kc_china'
        b = np.where(front, 3.6, np.where(rim, 6.6, 6.0))
        base[p] = b[p]
        gain[p] = (np.where(front, 0.6, 3.4) * (1 - 0.8 * shade_))[p]
    for w_ in (1, 2):
        p = who == w_
        local = w_ == 2
        lx, lz = slice_local(X, Z) if local else (X, Z)
        h, phi, zeta = ring_h(lx, lz)
        nn = normal(X, Z, local)
        if local:                                # the slice's normals turn with it
            c, s = math.cos(SLICE_ROT), math.sin(SLICE_ROT)
            nn = nn.copy()
            nx, nz = nn[..., 0] * c - nn[..., 2] * s, nn[..., 0] * s + nn[..., 2] * c
            nn[..., 0], nn[..., 2] = nx, nz
        diff = np.clip(nn @ LIGHT, 0, 1)
        # a cut face: inside the solid, well under its surface
        face = (Y < h - 0.35)
        rel = np.where(h > 0, Y / np.maximum(h, 1e-6), 0)
        across_ = np.abs(zeta)
        outer = zeta > 0
        icing_to = np.where(outer, drip(phi, True), drip(phi, False))
        icing = across_ < icing_to
        icing &= rel > 0.12
        sugar = across_ < 0.5 + 0.08 * np.sin(phi * 23 + 1.7)
        sug = sugar_of(phi)
        groove = (np.sin(phi * 15 + 2.2 * zeta) < -0.55)
        lit = diff * (1 - shade_)
        # crust
        q = p & ~face & ~icing
        kind[q], ramp[q] = 'crust', 'la_kc_crust'
        base[q] = (3.2 - 1.0 * groove)[q]
        gain[q] = (4.6 * lit)[q]
        q = p & ~face & icing & ~sugar
        kind[q], ramp[q] = 'icing', 'la_kc_icing'
        base[q] = 4.6
        gain[q] = (5.2 * lit)[q]
        for i, name in enumerate(SUGARS):
            q = p & ~face & icing & sugar & (sug == i)
            kind[q], ramp[q] = 'sugar', name
            base[q] = 3.6 + 0.6 * (i == 2)
            gain[q] = (4.4 * lit)[q]
        # the cut face: crumb with a wavy streak of cinnamon, crust round its curve, icing on top
        fd = zeta * W
        streak = (np.abs(rel - 0.46 - 0.12 * np.sin(fd * 0.9 + 0.5)) < 0.13) & (np.abs(fd) < 0.75 * W)
        crown = rel > 0.86
        rimc = across_ > 0.8
        q = p & face
        kind[q], ramp[q] = 'crumb', 'la_kc_crumb'
        base[q] = 6.2 if not local else 6.8
        gain[q] = 1.2
        q2 = q & streak & ~crown & ~rimc
        kind[q2], ramp[q2] = 'cinnamon', 'la_kc_cinn'
        base[q2] = 4.6
        q3 = q & rimc & ~crown
        kind[q3], ramp[q3] = 'crust', 'la_kc_crust'
        base[q3] = 5.0
        q4 = q & crown
        kind[q4], ramp[q4] = 'icing', 'la_kc_icing'
        base[q4] = 8.0
    # down to pixels: the most common kind, its steps averaged; small things win at a quarter
    out = {}
    for y in range(MARCH_TOP, N):
        for x in range(N):
            j = (y - MARCH_TOP) * SS
            ws = who[j:j + SS, x * SS:(x + 1) * SS].ravel()
            ks = kind[j:j + SS, x * SS:(x + 1) * SS].ravel()
            rs = ramp[j:j + SS, x * SS:(x + 1) * SS].ravel()
            bs = base[j:j + SS, x * SS:(x + 1) * SS].ravel()
            gs = gain[j:j + SS, x * SS:(x + 1) * SS].ravel()
            keys = list(zip(ks, rs))
            counts = {}
            for kk in keys:
                counts[kk] = counts.get(kk, 0) + 1
            best = max(counts, key=counts.get)
            if best[0] == '':
                continue
            for small in ('cinnamon',):
                c = {kk: v for kk, v in counts.items() if kk[0] == small}
                if c and max(c.values()) >= SS * SS // 4:
                    best = max(c, key=c.get)
            m = np.array([kk == best for kk in keys])
            wm = ws[m]
            out[(x, y)] = (best[0], best[1], float(bs[m].mean()), float(gs[m].mean()),
                           int(np.bincount(wm[wm >= 0]).argmax()) if (wm >= 0).any() else -1)
    # a lone pixel of one sugar inside another, or of sugar inside icing, takes its neighbours'
    for q, r in list(out.items()):
        if r[0] != 'sugar':
            continue
        nb = [out.get((q[0] + dx, q[1] + dy)) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        nb = [b for b in nb if b and b[0] in ('sugar', 'icing')]
        if nb and not any(b[1] == r[1] for b in nb):
            names = [b[1] for b in nb]
            twin = max(nb, key=lambda b: names.count(b[1]))
            out[q] = (twin[0], twin[1], r[2], r[3], r[4])
    return out


# ---- the room

def wall(f, art):
    for y in range(TABLE_TOP):
        for x in range(N):
            c = stops_colour(WALL, y)
            q = vnoise(x, y * 1.3, 6.0, 21)
            if q > 0.66:
                c = mix(c, '#F8DEAC', 0.35)
            elif q < 0.3:
                c = mix(c, '#DDB07A', 0.25)
            if x < 16:                             # the corner away from the window, in soft shade
                c = mix(c, '#C08C5E', 0.5 * smoothstep((16 - x) / 16))
            f[(x, y)] = c


def window(f, dim):
    """The tall window at the right: cream frame, gold morning in the pane, green shutter."""
    for y in range(3, TABLE_TOP):
        for x in range(WIN_X, N):
            if y <= 4 or x <= WIN_X + 1:
                c = '#FFF6E2' if (y == 3 or x == WIN_X) else '#D8BC9C'
            else:
                c = stops_colour(PANE, y)
                g = math.hypot(x - 66, (y - 4) * 1.2)
                if g < 16:
                    c = mix(c, '#FFF8DC', 0.55 * (1 - g / 16))
                c = mix(c, '#E6B488', dim)
            f[(x, y)] = c
    for y in range(3, TABLE_TOP):                  # the left shutter, folded open toward us
        for x in (WIN_X - 2, WIN_X - 1):
            slat = (y - 3) % 3
            s = 4.8 if slat == 0 else 3.2 if slat == 1 else 2.4
            if x == WIN_X - 2:
                s -= 0.6
            f[(x, y)] = shade('la_kc_shutter', s)
    for x in range(WIN_X - 3, N):                  # the sill
        f[(x, TABLE_TOP - 2)] = '#FFF8E8'
        f[(x, TABLE_TOP - 1)] = '#C8A488'


def fern(f):
    """A Boston fern in a hanging pot: a few long fronds arching out and down, each a tapering
    stroke lit on its upper edge, with the pane showing between them."""
    for y in range(0, 3):
        put(f, 55, y, '#6E4A3A')
    fronds = [((53, 5), (47, 4), (46, 13)), ((54, 6), (50, 8), (50, 16)), ((56, 7), (56, 10), (54, 14)),
              ((58, 6), (61, 7), (62, 15)), ((57, 6), (59, 10), (59, 17)), ((53, 5), (51, 4), (48, 8)),
              ((59, 5), (62, 4), (63, 8))]
    for i, (a, b, c) in enumerate(fronds):
        seen = {}
        for j in range(0, 41):
            t = j / 40
            x = (1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0]
            y = (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]
            seen.setdefault((round(x), round(y)), t)
        for (x, y), t in seen.items():
            put(f, x, y, shade('la_kc_shutter', 6.6 - 2.2 * t + 0.5 * (i % 2)))
            if t < 0.7:                                 # the frond's darker underside
                q = (x, y + 1)
                if q not in seen:
                    put(f, x, y + 1, shade('la_kc_shutter', 2.6 + 0.6 * (i % 3)))
    pk.sprite(f, 52, 3, [".oooooo.", "OOOOOOOd", ".ooooOd.", "..dddd.."],
              {'o': '#D87A48', 'O': '#F09C60', 'd': '#9A4A30'})


BEAD_STRANDS = (('la_kc_gold', 2, 0.0), ('la_kc_green', 5, 0.7), ('la_kc_purple', 8, 1.3))


def beads(f):
    """Art only: three strands of plain carnival beads swagged across the wall from two nails."""
    nails = (1, 22, 43)
    for ramp, sag, ph in BEAD_STRANDS:
        for a, b in zip(nails, nails[1:]):
            for i in range(0, (b - a) * 3 + 1):
                t = i / ((b - a) * 3)
                x = a + (b - a) * t
                y = 3 + 4 * t * (1 - t) * (sag + 4) + (ph if 0.1 < t < 0.9 else 0)
                xi, yi = round(x), round(y)
                if (xi + int(ph * 3)) % 2 == 0:
                    put(f, xi, yi, shade(ramp, 7.6))
                    put(f, xi, yi + 1, shade(ramp, 4.4))
    for x in nails:
        put(f, x, 3, '#6A4A3A')


def shelf(f):
    """Art only: a little shelf on the wall with a jar of red beans, a jar of rice and a pot of basil."""
    for x in range(12, 37):
        put(f, x, 26, shade('la_kc_table', 7.4))
        put(f, x, 27, shade('la_kc_table', 4.2))
        put(f, x, 28, mix(stops_colour(WALL, 28), '#B07A50', 0.35))
    for x in (14, 34):
        put(f, x, 28, shade('la_kc_table', 3.6))
        put(f, x, 29, shade('la_kc_table', 3.6))
    glass = {'g': '#F4ECDA', 'G': '#C8B8A8', 'r': '#8E2A26', 'R': '#B84A3A', 'w': '#FFF8E8', 'W': '#E2D6BE',
             'l': '#D8A048', 'L': '#9A6A2C'}
    pk.sprite(f, 15, 18, [".lllll.", ".LLLLL.", "gRrrRrG", "grRrrrG", "gRrrRrG", "grrRrrG", "gRrrrRG",
                          "GrrRrrG"], glass)
    pk.sprite(f, 23, 20, [".llll.", ".LLLL.", "gwwWwG", "gWwwwG", "gwwwWG", "GwWwwG"], glass)
    leaf = {'a': shade('la_kc_shutter', 7.6), 'b': shade('la_kc_shutter', 5.0), 'p': '#D87A48', 'P': '#A04C30'}
    pk.sprite(f, 29, 18, ["..a.a..", ".abab.a", "aabbaab", ".babba.", "..bab..", ".ppppp.", ".pPPPp.", "..PPP.."],
              leaf)


def cup(f, dim):
    """A cup of cafe au lait on its saucer at the back left."""
    rows = [".wwwwww..",
            "wcCCCCcw.",
            "WwccccwWh",
            "Wwwwwwwh.h",
            ".Wwwwwwhh",
            "..Wwwws..",
            "SSSSSSSSs"]
    legend = {'w': shade('la_kc_shutter', 6.4 - 1.4 * dim), 'W': shade('la_kc_shutter', 3.6), 's': '#A898B8',
              'S': '#E8E0E4', 'c': '#B47A48', 'C': '#E0B488', 'h': shade('la_kc_shutter', 5.0)}
    pk.sprite(f, 0, 38, rows, legend)


# ---- the cat on the sill, facing left, in profile

CAT_INK = {'b': shade('la_kc_tabby', 5.6), 'd': shade('la_kc_tabby', 2.6), 'l': shade('la_kc_tabby', 8.8),
           'e': '#5E5C3E', 'n': '#C49484'}
CAT = {
    'sit': ["..d...d......",
            "..bd..bd.....",
            ".bbbbbbd.....",
            "nebbbbbd.....",
            ".llbbbd......",
            "..lbbbd......",
            "..lbbbbdd....",
            "..lbbdbbbd...",
            "..lbbbdbbbd..",
            "..lbbbbdbbd..",
            ".lll.lbbbbddddd"],
    'curl': ["..d...d......",
             "..bd..bd.....",
             ".bbbbbbd.....",
             "nebbbbbd.....",
             ".llbbbd......",
             "..lbbbd......",
             "..lbbbbdd....",
             "..lbbdbbbd...",
             "..lbbbdbbbd.d",
             "..lbbbbdbbd.d",
             ".lll.lbbbbddd"],
    'lean': [".............",
             "..d...d......",
             "..bd..bd.....",
             ".bbbbbbdd....",
             "nebbbbbbbd...",
             ".llbbbbdbbd..",
             "..lbbbbbdbbd.",
             "..lbbbbbbdbd.",
             "..lbbbbbbbbd.",
             "..lbbbbbbbbd.",
             ".lll.lbbbbddddd"],
    'sniff': ["..............",
              "..............",
              "..d...d.......",
              "..bd..bd......",
              ".bbbbbbddd....",
              "nebbbbbbbdd...",
              ".llbbbbdbbbd..",
              "...lbbbbdbbbd.",
              "...lbbbbbdbbd.",
              "...lbbbbbbbbd.",
              "..lll.lbbbbddddd"],
    'paw': ["..............",
            "..............",
            "..d...d.......",
            "..bd..bd......",
            ".bbbbbbddd....",
            "nebbbbbbbdd...",
            ".llbbbbdbbbd..",
            "ll.lbbbbdbbbd.",
            "...lbbbbbdbbd.",
            "...lbbbbbbbbd.",
            "....l.lbbbbddddd"],
}
CAT_X, CAT_Y = 50, 28


def cat_pose(k):
    """Sit 0-8, lean 9-11, sniff 12-17, paw 18-23, sniff 24-26, lean 27-29, curl 30-35, sit."""
    for until, pose in ((9, 'sit'), (12, 'lean'), (18, 'sniff'), (24, 'paw'), (27, 'sniff'),
                        (30, 'lean'), (36, 'curl')):
        if k < until:
            return pose
    return 'sit'


def cat(f, k):
    rows = CAT[cat_pose(k)]
    x0 = CAT_X - (1 if cat_pose(k) in ('sniff', 'paw') else 0)
    pk.sprite(f, x0, CAT_Y, rows, CAT_INK)


# ---- light

def sun_at(k):
    """1 in full sun, down to 0.45 while the cloud passes (frames 24-45), on the beat."""
    return 1.0 - 0.55 * pk.hold(beat(k), 48, (24, 33), (36, 45))


GLINTS = []


def pick_glints(model):
    """Four sugar grains in good light, far apart, that catch the sun one at a time."""
    cands = sorted([(v[3], q) for q, v in model.items() if v[0] == 'sugar' and v[3] > 3.0], reverse=True)
    chosen = []
    for _, q in cands:
        if all(abs(q[0] - c[0]) + abs(q[1] - c[1]) > 7 for c in chosen):
            chosen.append(q)
        if len(chosen) == 4:
            break
    phases = (0.1, 0.26, 0.4, 0.88)
    return list(zip(chosen, phases))


def face_of(who):
    """The crumb pixels of a cut face (1 the cake's, 2 the slice's), and their middle."""
    px = [q for q, r in MODEL.items() if r[0] == 'crumb' and r[4] == who]
    cx = round(sum(q[0] for q in px) / len(px))
    cy = round(sum(q[1] for q in px) / len(px))
    return set(px), cx, cy


# one unbroken wavy streak, never two marks side by side (they read as eyes)
SWIRL = ((-4, -1, 6.0), (-3, -1, 5.0), (-2, 0, 5.0), (-1, 0, 5.4), (0, 0, 6.0), (1, -1, 6.4), (2, -1, 7.0))


def swirls(f):
    """The cinnamon in each cut face: a broken wavy streak through the crumb."""
    for who in (1, 2):
        px, cx, cy = face_of(who)
        for dx, dy, st in SWIRL:
            q = (cx + dx, cy + dy)
            if q in px:
                f[q] = shade('la_kc_cinn', st)


def charm(f, k):
    """A plain gold bean just showing in the slice's crumb, with a gleam that comes and goes once."""
    px, cx, cy = face_of(2)
    x, y = min(px, key=lambda q: abs(q[0] - cx - 1) + abs(q[1] - cy - 1))
    g = pk.bump(beat(k) / 48 + 0.02, 0.16)
    pk.sprite(f, x, y, ["hG", "gd"], {'h': mix('#FFE680', '#FFFCE0', g), 'G': '#F2B826', 'g': '#D89A16',
                                       'd': '#8E5A10'})


def colour_of(rec, sun):
    kind, ramp, b, g, _ = rec
    return shade(ramp, b + g * sun)


MODEL = {}


def paint(v):
    n = v.n
    if not MODEL:
        MODEL.update(classify())
        GLINTS.extend(pick_glints(MODEL))
    frames = []
    base = {}
    wall(base, v.art)
    if v.art:
        beads(base)
        shelf(base)
    for k in range(n):
        f = dict(base)
        sun = sun_at(k)
        dim = 1 - sun
        window(f, dim * 0.5 if v.art else 0.0)
        fern(f)
        for q, rec in MODEL.items():
            f[q] = colour_of(rec, sun)
        for (q, ph) in GLINTS:
            a = pk.bump(beat(k) / n - ph, 0.14) * min(1.0, sun * 1.6 - 0.6)
            if a > 0.05:
                rec = MODEL[q]
                f[q] = mix(f[q], shade(rec[1], 10.0), a)
        cup(f, dim * 0.4)
        charm(f, k)
        cat(f, k)
        frames.append(f)
    # the steam: soft wisps rising from the cup in the left columns, on the beat
    cells = [(x, y) for x in range(0, 10) for y in range(16, 38)]

    def alpha(x, y):
        h = 37 - y
        cx = 4.2 + 1.4 * math.sin(h * 0.3) - h * 0.05
        w = 1.9 + h * 0.08
        a = max(0.0, 1 - abs(x + 0.5 - cx) / w) ** 0.8
        a *= min(1.0, (h + 1) / 3.0) * max(0.0, 1 - h / 21.0)
        a *= 0.6 + 0.4 * vnoise(x, y, 3.0, 5)
        return min(1.0, 1.2 * a)

    def phase(x, y):
        return -(37 - y) / 12.0 + 0.12 * vnoise(x, y, 4.0, 9)

    veil = pk.veil_alpha(n, cells, alpha, phase, width=1.0)
    frames = [pk.lay_veil(f, veil[beat(k)], '#FFFFFF') for k, f in enumerate(frames)]
    pk.press(v, frames, 'kitchen')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, skies={'gold wall': WALL})
    pk.review(SLUG, keys=(0, 12, 20, 32))
    pk.finish(problems, code)
