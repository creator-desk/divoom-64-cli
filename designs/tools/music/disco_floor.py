"""disco-floor: Disco Floor, Music I: Late Night Radio's disco night.

The dance floor of a club late at night, under a mirror ball. On the face the club's dark
ceiling (the kit's calm dark) runs off the panel's edges behind the clock, and the ball hangs
just under the date on a short rod that disappears into that dark: a silver sphere of small
square facets with dark seams between them, those turned up toward the spotlight blazing
silver, those turned down showing the floor's colours, the rest the dark room. Below it a fan
of thin rays, the spotlight thrown back off the facets, spreads through the haze.

The floor is square glass tiles in one-point perspective, four rows deep, each lit from below:
dark at its frame, glowing brightest in its middle, every other tile a little dimmer, so it
reads as a checkerboard; each row runs through magenta, amber, violet and teal, and the far
rows fade into the haze. Over the floor's back edge the haze glows rose and violet with the
floor's light, and three dancers of our own stand against it in silhouette, spaced across the
floor with air round the ball: dark shapes, every limb at least two pixels thick (the small
woman's upper arms one) and every head round on a narrow neck, each rimmed in the colour of the tile it stands on, strongly on
the side toward the middle of the room and on top. At the front left a man in flared trousers
with both arms up in a V, clear of his head; at the front right a woman turning, one arm raised
clear of her head and the other held out level, her skirt and long hair swinging; at the back
on the left, smaller, a woman in a short dress with a big round head of hair. No famous pose:
nobody points across the room.

The loop is two bars of the tune (20 frames of 200 ms, 120 bpm: a beat is 2.5 frames):
- the ball turns two facets a loop; four glints, set a beat apart, flare on facets across its
  lit side in turn (one every beat), each with a small four-point star;
- the rays turn with it, one ray's gap a loop, each fading in at one side and out at the other;
- sparkles (20 on the face, so the dark wall round the ball stays quiet, and 40 in the art
  version) drift slowly right across the walls, the dancers and the floor, each fading in and
  out over 12 frames;
- each tile swaps to the colour two along and back once each in the loop (every 2 s), the
  change spreading outward from under the ball in slow rings, so no step changes more than 5
  of the 44 tiles; the haze, the ball's lower facets and the dancers' rims follow the tiles;
- the dancers move a beat a pose, each pose held two or three frames: on beats one and three
  both feet are on the floor and one knee is bent, on two the weight is on one leg and the other
  foot is lifted, on four the other way round, and a foot that is down stays on its pixels; two
  legs show in every pose, the one toward the room rimmed and the other plain, at the front a
  tone lighter than the floor's joints; the woman at the front turns
  once a bar (front, side on, her back, side on), and the woman at the back throws her arm up
  on the first beat of each bar (frames 0-1 and 10-11).
No pixel changes faster than twice a second, over the loop or in a single flicker: the dancers'
poses are held, the ball's facets hold their light through a dip shorter than half a second,
any sparkle that would make a pixel blink faster is left out, and wherever a pixel's light would
still go on, off and on again within half a second it holds instead. Each is measured with a
margin, and the scenes are read back after their colours are fitted to the palette and built
again with any flicker the fit made held too. Nothing changes in the clock's space or within
three pixels of it.

The art version hangs the ball higher and larger from a box truss across the ceiling, with
two cans on the side walls whose beams cross the haze up to it and its rays fanning out all
round, the floor and the dancers as on the face, and sparkles over the whole wall.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import music_kit as mk  # noqa: E402
from music_kit import C, N, near_calm, mix, smoothstep  # noqa: E402

SLUG = 'disco-floor'
FRAMES = 20
SPEED = 200          # 20 frames of 200 ms: 4 s, two bars of the tune at 120 bpm (a beat is 2.5 frames)
BAR = 10             # frames a bar
META = {"title": "Disco Floor", "category": "creative",
        "description": "A mirror ball throws sparkles over a lit dance floor of coloured tiles and dancers "
                       "in silhouette. #disco #dancefloor #pixelart"}


def lit(c, k):
    """A colour scaled toward black (k < 1) or toward white (k > 1)."""
    return mix(c, '#000000', 1 - k) if k <= 1 else mix(c, '#FFFFFF', min(1.0, k - 1))


def avg(cs):
    cs = list(cs)
    return mk.hexc([sum(mk.rgb(c)[q] for c in cs) / len(cs) for q in range(3)])


# ---- the floor: square tiles in one-point perspective, lit from below

VX, VY = 32.0, 14.0      # the vanishing point (eye level, behind the clock)
FH = 50.0                # focal length x eye height: depth 1 is the panel's foot
FLOOR_TOP = 46           # the floor's back edge
ROWS = 4
Z_BACK = FH / (FLOOR_TOP - VY)
T = (Z_BACK - 1.0) / ROWS
F = 8.5 / T              # a tile at the front is 8.5 px wide

# each colour: a tile's edge, its body and its glowing middle
TILE = {
    'magenta': ('#3E0834', '#A81E84', '#FF6AC8'),
    'amber':   ('#4A1E06', '#BC6618', '#FFC060'),
    'violet':  ('#1C0C44', '#5C32B0', '#AE88FF'),
    'teal':    ('#062A34', '#11808C', '#70E4DC'),
}
CYCLE = ['magenta', 'amber', 'violet', 'teal']
CHANGE = 10              # frames between a tile's colour changes: one every 2 s, twice a loop
WAVE = 2.45              # frames the change takes to travel a tile outward
# where the wave starts: under the ball, a fifth of a tile off the middle, so tiles on either
# side change a frame apart and never more than 5 of the 44 change at once
CENTRE = (0.2, 1.5)
GROUT = '#0A0512'
HAZE = '#4A2058'         # what the far rows fade toward: the haze


def tile_at(x, y):
    """The tile under screen point (x, y): (i, j, u, w), u and w the point's place in it, 0..1."""
    z = FH / max(0.01, y - VY)
    X = (x - VX) * z / F
    j = (z - 1.0) / T
    i = X / T + 0.5
    return math.floor(i), math.floor(j), i - math.floor(i), j - math.floor(j)


def tile_name(i, j, k):
    """The colour tile (i, j) shows in frame k: every row runs through the four colours, the next
    row two along, and every CHANGE frames each tile swaps to the colour two along (magenta and
    violet, amber and teal, a change of hue at much the same lightness) and later swaps back, the
    change spreading outward from under the ball in rings."""
    ci, cj = CENTRE
    psi = int(math.floor(WAVE * math.hypot(i - ci, j - cj) + 0.5))
    swap = ((k - psi) // CHANGE) % 2
    return CYCLE[(i + 2 * j + 2 * swap) % 4]


def tile_rgb(i, j, k, part=1):
    return TILE[tile_name(i, j, k)][part]


def floor_frame(k, ss=3):
    """The floor in frame k: {(x, y): colour}, each tile a glowing pane in a dark frame."""
    out = {}
    g = 0.075                                      # the frame's half width, in tiles
    for y in range(FLOOR_TOP, N):
        for x in range(N):
            acc = [0.0, 0.0, 0.0]
            for sy in range(ss):
                for sx in range(ss):
                    i, j, u, w = tile_at(x + (sx + 0.5) / ss, y + (sy + 0.5) / ss)
                    if j >= ROWS or min(u, 1 - u, w, 1 - w) < g:
                        c = GROUT
                    else:
                        edge, body, hot = TILE[tile_name(i, j, k)]
                        e = max(abs(u - 0.5), abs(w - 0.5)) * 2
                        s = 1 - smoothstep((e - 0.05) / 0.95)
                        c = mix(edge, body, min(1.0, s / 0.55)) if s < 0.55 else mix(body, hot, (s - 0.55) / 0.45)
                        if (i + j) % 2:
                            c = lit(c, 0.8)                         # the checkerboard: every other pane a little dimmer
                        c = mix(c, HAZE, 0.38 * (j / (ROWS - 1)) ** 1.2)  # the far rows in the haze
                    r = mk.rgb(c)
                    for q in range(3):
                        acc[q] += r[q]
            out[(x, y)] = mk.hexc([a / (ss * ss) for a in acc])
    return out


# ---- the haze: the floor's coloured light in the air over it

HAZE_TOP = 28            # the haze over the floor fades out above this row


HAZE_C = '#7A2C6C'        # the haze's own colour where the floor lights it: a warm rose


def haze_colour(x, k):
    """The haze's colour over column x in frame k: its own violet, warmed by the tiles below."""
    cs = []
    for dx in range(-10, 11, 4):
        i, _, _, _ = tile_at(x + 0.5 + dx, FLOOR_TOP + 2.0)
        cs.append(tile_rgb(i, ROWS - 1, k, 2))
    return mix(HAZE_C, lit(avg(cs), 0.8), 0.45)


def haze_frame(v, k):
    """The floor's coloured light in the haze over it, strongest at the floor, in frame k."""
    out = {}
    for y in range(HAZE_TOP, FLOOR_TOP):
        a = 0.92 * smoothstep((y - HAZE_TOP) / (FLOOR_TOP - HAZE_TOP)) ** 1.25
        for x in range(N):
            if not v.art and near_calm(x, y):
                continue
            p = v.back.get(x, y)
            out[(x, y)] = mix(p[1], haze_colour(x, k), a)
    return out


# ---- the mirror ball

BALL_FACE = (32.5, 36.5, 8.0)        # centre x, y and radius on the face: low, under the date
BALL_ART = (32.5, 17.5, 9.0)         # the art version: high in the middle, hung from the rig
NF, NL = 16, 8                       # facets round the ball, and from pole to pole
DPHI, DLAM = 2 * math.pi / NF, math.pi / NL
# facets the ball turns a loop: its facets' pattern repeats every TURN facets round it, so the
# loop closes
TURN = 2


def hash01(*a):
    """A steady pseudo-random 0..1 from whole numbers (each facet's own shade)."""
    h = 0x811C9DC5
    for v in a:
        h = ((h ^ (int(v) & 0xFFFF)) * 0x1000193) & 0xFFFFFFFF
    h ^= h >> 15
    h = (h * 0x2C1B3C6D) & 0xFFFFFFFF
    h ^= h >> 12
    return (h & 0xFFFF) / 65535.0


# the glints: a facet flares when it turns to face a light. Each is (the facet's place round the
# ball, in facets from the front; its latitude, rad; the frame it flares in): the lights are set
# so the flares come one after another across the lit side.
GLINTS = [(-1, 0.45, 0.0), (1, 0.1, 2.5), (-2, -0.2, 5.0), (0, 0.6, 7.5)]


def glint_lights():
    """The direction of each glint's light, so its facet flares in its frame (and again a half
    loop later, as the next facet but one comes round): a flare on every beat."""
    out = []
    for (fi, lam, kpk) in GLINTS:
        phi = DPHI * (fi + 0.5) - TURN * DPHI * kpk / FRAMES
        lam = (math.floor((lam + math.pi / 2) / DLAM) + 0.5) * DLAM - math.pi / 2
        n = (math.cos(lam) * math.sin(phi), -math.sin(lam), math.cos(lam) * math.cos(phi))
        out.append((2 * n[2] * n[0], 2 * n[2] * n[1], 2 * n[2] * n[2] - 1))
    return out


LIGHTS = glint_lights()
SPEC = (-0.42, -0.5, 0.76)           # where the spotlight's reflection is brightest: the upper left


def ball_frame(cx, cy, R, k):
    """The ball in frame k: {(x, y): colour}, and each glint's strength {glint: (x, y, 0..1)}.
    Each facet is a little flat mirror: what it shows depends on where it faces. Those turned
    up to the spotlight blaze silver, those turned down show the floor's colours, the rest the
    dark room, each a little different; dark seams run between them."""
    out, flare = {}, {}
    th = TURN * DPHI * k / FRAMES
    sl = math.sqrt(sum(a * a for a in SPEC))
    spec = tuple(a / sl for a in SPEC)
    for y in range(int(cy - R) - 1, int(cy + R) + 2):
        for x in range(int(cx - R) - 1, int(cx + R) + 2):
            dx, dy = (x + 0.5 - cx) / R, (y + 0.5 - cy) / R
            r2 = dx * dx + dy * dy
            if r2 > 1.0:
                continue
            nz = math.sqrt(1 - r2)
            phi = math.atan2(dx, nz) + th
            lam = math.asin(max(-1.0, min(1.0, -dy)))
            fi, fj = math.floor(phi / DPHI), math.floor((lam + math.pi / 2) / DLAM)
            pc = (fi + 0.5) * DPHI - th
            lc = (fj + 0.5) * DLAM - math.pi / 2
            n = (math.cos(lc) * math.sin(pc), -math.sin(lc), math.cos(lc) * math.cos(pc))
            # the facet's normal against the half vector between the eye and the spotlight
            hv = sum(a * b for a, b in zip(n, spec))
            rnd = hash01(fi % TURN, fj, 7)
            down = smoothstep((n[1] + 0.05) / 0.6)                # how squarely it faces the floor
            if hash01(fi % TURN, fj, 11) < down:
                fc = tile_rgb(int(hash01(fi % TURN, fj, 3) * 9) - 4, int(hash01(fi % TURN, fj, 5) * 4), k, 2)
                c = mix('#241C36', fc, 0.3 + 0.5 * rnd * (0.5 + 0.5 * down))   # turned down: the floor's colours
            else:
                c = mix('#1E1C30', '#5C5A7C', rnd)                # the dark room
            sheen = max(0.0, hv) ** 3
            c = mix(c, mix('#B8B8D4', '#F4F4FF', rnd), min(1.0, 1.25 * sheen))
            # the seams between facets
            u = phi / DPHI - fi
            w = (lam + math.pi / 2) / DLAM - fj
            seam = min(u, 1 - u) * nz * R * DPHI < 0.4 or min(w, 1 - w) * R * DLAM < 0.4
            if seam:
                c = lit(c, 0.62)
            if r2 > 0.82:
                c = lit(c, 0.7)
            # the glints: a facet flaring as it turns to face a light
            rr = (2 * n[2] * n[0], 2 * n[2] * n[1], 2 * n[2] * n[2] - 1)
            for gi, L in enumerate(LIGHTS):
                g = max(0.0, sum(a * b for a, b in zip(rr, L))) ** 140
                if g > 0.03:
                    c = mix(c, '#FFFFFF', min(1.0, g * 1.4))
                    if g > flare.get(gi, (0, 0, 0))[2]:
                        flare[gi] = (x, y, g)
            out[(x, y)] = c
    return out, flare


def stars(flare):
    """A four-point star round each glint as it flares: {(x, y): 0..1}."""
    out = {}
    for (gx, gy, g) in flare.values():
        if g < 0.35:
            continue
        arm = 1 if g < 0.6 else 2 if g < 0.9 else 3
        for d in range(1, arm + 1):
            a = min(1.0, 1.2 * g) * (1 - 0.28 * d)
            for (x, y) in ((gx + d, gy), (gx - d, gy), (gx, gy + d), (gx, gy - d)):
                out[(x, y)] = max(out.get((x, y), 0.0), a)
    return out


# ---- the rays: the spotlight's light thrown back off the facets, a fan of thin shafts in the haze

RAY_C = '#FFE6E0'
RAY_GAP = 17.0           # degrees between the rays
RAY_LEN = 28.0           # px a ray shows beyond the ball


def rays(v, cx, cy, R, k):
    """The fan of rays below the ball in frame k: {(x, y): 0..1}. The fan turns with the ball,
    one ray's gap a loop, each ray fading in at one side and out at the other."""
    lo, hi = (8.0, 172.0) if not v.art else (-24.0, 204.0)
    out = {}
    shift = RAY_GAP * k / FRAMES
    m = 0
    while True:
        a = lo + RAY_GAP * m - shift + RAY_GAP
        m += 1
        if a > hi + RAY_GAP:
            break
        if a < lo or a > hi:
            continue
        edge = smoothstep(min(a - lo, hi - a) / 22.0)
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        for y in range(N):
            for x in range(N):
                px, py = x + 0.5 - cx, y + 0.5 - cy
                t = px * ux + py * uy
                if t < R + 0.5 or t > R + RAY_LEN:
                    continue
                d = abs(px * uy - py * ux)
                s = math.exp(-(d / (0.45 + 0.03 * t)) ** 2)
                fade = (1 - (t - R) / RAY_LEN) ** 1.3 * smoothstep((t - R) / 3.0)
                val = (0.34 if v.art else 0.3) * s * fade * edge
                if val > 0.02:
                    out[(x, y)] = max(out.get((x, y), 0.0), val)
    return out


# ---- the spotlights: two small cans on the side walls, their beams through the haze to the ball

def beam(p0, p1, w0, w1):
    """A soft beam from p0 to p1, w0 px wide at p0 and w1 at p1, brightest along its middle and
    fading a little as it goes: {(x, y): 0..1}."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    out = {}
    for y in range(N):
        for x in range(N):
            px, py = x + 0.5 - x0, y + 0.5 - y0
            t = px * ux + py * uy
            if t < 0 or t > L:
                continue
            d = abs(px * uy - py * ux)
            hw = 0.5 * (w0 + (w1 - w0) * t / L)
            s = math.exp(-1.4 * (d / (hw + 0.6)) ** 2)
            if s > 0.04:
                out[(x, y)] = s * (1.0 - 0.35 * t / L)
    return out


LAMPS = [(2.0, 33.5), (62.0, 33.5)]   # the art version's cans, on the side walls


def lamps(v):
    """The two cans on the walls: a dark body, a bright lens toward the ball."""
    for (lx, ly), side in zip(LAMPS, (1, -1)):
        x, y = int(lx), int(ly)
        for (dx, dy, c) in ((0, -1, '#3A3248'), (0, 0, '#4A4058'), (0, 1, '#241E30'), (-side, 0, '#1A1626'),
                            (-side, -1, '#141020'), (-side, 1, '#141020'), (side, 0, '#FFF6DE'),
                            (side, -1, '#E8D0A8'), (side, 1, '#A88E70')):
            if 0 <= x + dx < N:
                v.base.put(x + dx, y + dy, C(c))


TRUSS = (2, 6)           # the art version's ceiling truss: its top and bottom rails' rows


def truss(v):
    """The art version's rig: a box truss across the ceiling, two rails with a zigzag of braces
    between them, lit faintly from below."""
    y0, y1 = TRUSS
    for x in range(N):
        v.base.put(x, y0 - 1, C('#1A1828'))
        v.base.put(x, y0, C('#4A4862'))
        v.base.put(x, y1, C('#5A5874'))
        v.base.put(x, y1 + 1, C('#22202E'))
        ph = x % 6
        yb = y0 + 1 + (ph if ph < 3 else 5 - ph) * (y1 - y0 - 2) / 2.0
        v.base.put(x, int(round(yb)), C('#34324A'))


# ---- the dancers: silhouettes of our own, drawn from joints so they move smoothly

def seg_d(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    ll = dx * dx + dy * dy
    t = 0.0 if ll == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / ll))
    return math.hypot(px - ax - t * dx, py - ay - t * dy), t


def inside_poly(px, py, pts):
    c = False
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        if (ay > py) != (by > py) and px < ax + (bx - ax) * (py - ay) / (by - ay):
            c = not c
    return c


def raster(shapes, fx, fy, s):
    """The pixels a figure's shapes cover, placed with its feet at (fx, fy) and scaled by s:
    {(x, y): part}. shapes: ('cap', part, x0, y0, x1, y1, r0, r1), ('disc', part, x, y, rx, ry)
    or ('poly', part, [(x, y), ...]), in px of the figure at scale 1, y up from its feet."""
    out = {}
    for sh in shapes:
        kind, part = sh[0], sh[1]
        if kind == 'cap':
            _, _, x0, y0, x1, y1, r0, r1 = sh
            xs, ys = (x0, x1), (y0, y1)
            pad = max(r0, r1)
        elif kind == 'disc':
            _, _, cx, cy, rx, ry = sh
            xs, ys, pad = (cx,), (cy,), max(rx, ry)
        else:
            pts = sh[2]
            xs, ys, pad = [p[0] for p in pts], [p[1] for p in pts], 0
        X0 = int(math.floor(fx + s * (min(xs) - pad))) - 1
        X1 = int(math.ceil(fx + s * (max(xs) + pad))) + 1
        Y0 = int(math.floor(fy + s * (min(ys) - pad))) - 1
        Y1 = int(math.ceil(fy + s * (max(ys) + pad))) + 1
        for y in range(Y0, Y1 + 1):
            for x in range(X0, X1 + 1):
                qx, qy = (x + 0.5 - fx) / s, (y + 0.5 - fy) / s
                if kind == 'cap':
                    d, t = seg_d(qx, qy, x0, y0, x1, y1)
                    hit = d <= r0 + (r1 - r0) * t
                elif kind == 'disc':
                    hit = ((qx - cx) / rx) ** 2 + ((qy - cy) / ry) ** 2 <= 1
                else:
                    hit = inside_poly(qx, qy, pts)
                if hit:
                    out[(x, y)] = part
    return out


def limb(part, pts, r0, r1=None):
    r1 = r0 if r1 is None else r1
    out = []
    n = len(pts) - 1
    for i, ((ax, ay), (bx, by)) in enumerate(zip(pts, pts[1:])):
        out.append(('cap', part, ax, ay, bx, by, r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n))
    return out


# Each bar is four poses, one a beat, held two or three frames so no edge flickers: a dip on
# beats one and three (frames 0-1 and 5-6), a step right on two (2-4) and left on four (7-9).
SEG = [0, 0, 1, 1, 1, 2, 2, 3, 3, 3]
STEP = [0.0, 1.0, 0.0, -1.0]          # side to side, px, each beat
DIP = [1, 0, 1, 0]                    # knees bent on one and three


def man_arms_up(k):
    """A man with both arms up in a V, well clear of his head, stepping side to side in flared
    trousers."""
    s = SEG[k % BAR]
    u = STEP[s] * 1.0
    b = DIP[s] * 1.0
    hx = -0.35 * u
    sh = []
    for side in (-1, 1):
        sh += limb('arm', [(side * 3.1 + u, -18.6 + b), (side * 4.5 + u, -22.2 + b),
                           (side * 5.7 + 1.1 * u, -26.3 + b)], 1.25, 1.2)
        sh.append(('disc', 'hand', side * 5.9 + 1.1 * u, -27.0 + b, 1.3, 1.35))
    sh.append(('poly', 'body', [(-3.9 + u, -19.9 + b), (3.9 + u, -19.9 + b), (2.5 + hx, -12.8 + b),
                                (-2.5 + hx, -12.8 + b)]))
    sh.append(('poly', 'body', [(-2.7 + hx, -13.4 + b), (2.7 + hx, -13.4 + b), (2.9 + hx, -10.6 + b),
                                (-2.9 + hx, -10.6 + b)]))
    sh.append(('cap', 'body', u, -19.6 + b, u, -21.0 + b, 1.0, 1.0))
    sh.append(('disc', 'head', u * 1.1, -23.1 + b, 2.15, 2.35))
    return sh


# her turn, a beat a pose: facing us, side on, her back to us (the first pose mirrored), side on
TWIRL_FACE = [1.0, 0.0, -1.0, 0.0]        # which way she faces: 1 front, -1 away, 0 side on
TWIRL_SKIRT = [1.0, 0.5, -1.0, -0.5]      # the skirt's swing as she goes round


def woman_twirl(k):
    """A woman turning once a bar: one arm raised clear of her head, the other held out level,
    her skirt flaring to one side and her long hair to the other. Seen from behind she is her
    own silhouette mirrored; side on she is narrower, the held-out arm short toward us."""
    s = SEG[k % BAR]
    m = TWIRL_FACE[s]
    side_on = m == 0
    sw = TWIRL_SKIRT[s]
    mx = 1.0 if m >= 0 else -1.0
    w = 0.66 if side_on else 1.0
    u = 0.4 * sw
    sh = []
    hem = (5.2 + 1.0 * abs(sw)) * (0.8 if side_on else 1.0)
    sh.append(('poly', 'skirt', [(-2.0 * w + u, -14.0), (2.0 * w + u, -14.0), (hem + 1.8 * sw, -7.4),
                                 (1.2 * sw, -6.7), (-hem + 1.8 * sw, -7.4)]))
    sh.append(('poly', 'body', [(-2.9 * w + u, -19.7), (2.9 * w + u, -19.7), (1.8 * w + u, -13.6),
                                (-1.8 * w + u, -13.6)]))
    sh.append(('cap', 'body', u, -19.5, u, -20.9, 0.95, 0.95))
    sh.append(('disc', 'head', u + 0.2 * mx, -22.8, 2.0 * (0.92 if side_on else 1.0), 2.25))
    sh.append(('cap', 'hair', u - 0.2 * mx, -23.2, u - 1.0 * sw - 1.0 * mx, -18.4, 1.7, 1.35))
    # the raised arm, on her left, its elbow well out and a clear gap between it and her head
    ax = -2.5 * w * mx + u
    sh += limb('arm', [(ax, -19.0), (ax - 4.0 * mx, -20.4), (ax - 1.8 * mx, -25.1)], 1.25, 1.15)
    sh.append(('disc', 'hand', ax - 1.5 * mx, -25.9, 1.4, 1.3))
    # the other held out level at her right; side on it points at us, so it is short
    reach = 2.0 if side_on else REACH
    sh += limb('arm', [(2.5 * w * mx + u, -18.8), ((2.5 + 0.55 * reach) * mx + u, -19.4),
                       ((2.5 + reach) * mx + u, -19.9)], 1.25, 1.15)
    return sh


REACH = 4.4                       # how far the twirler's held-out arm reaches, facing us or away


SWAY_PHASE = 0                    # beats her step side to side runs behind the man's


def woman_throw(k):
    """A woman in a short dress with a big round head of hair, stepping side to side. Her arms are
    in ARMS: bent and clear of her body on every beat, one thrown up on the first of each bar. She stands at the
    back of the floor, drawn smaller, so her shapes are made thicker to stay two pixels wide, and
    her neck is narrow so her head stays round and clear."""
    s = SEG[k % BAR]
    u = STEP[(s + SWAY_PHASE) % 4] * 1.1
    b = DIP[s] * 0.8
    sh = []
    sh.append(('poly', 'skirt', [(-2.2 - 0.3 * u, -13.4 + b), (2.2 - 0.3 * u, -13.4 + b), (4.4 - 0.6 * u, -7.6 + b),
                                 (-4.4 - 0.6 * u, -7.6 + b)]))
    sh.append(('poly', 'body', [(-3.2 + u, -19.8 + b), (3.2 + u, -19.8 + b), (2.0, -12.8 + b), (-2.0, -12.8 + b)]))
    sh.append(('cap', 'body', u, -19.5 + b, u, -21.2 + b, 0.95, 0.95))
    sh.append(('disc', 'head', u, -24.0 + b, 2.95, 2.95))
    return sh


# The legs, drawn pixel by pixel in the panel's own columns, a pose a beat: from the first row
# down, the columns of the leg on our left and of the one on our right. On two and
# four the weight is on one leg, straight, and the other's foot is off the floor, its knee out;
# on one and three that foot is down again, its knee still bent. A foot that is down is always
# on the same pixels.
def legs(first, *beats):
    out = []
    for beat in beats:
        px = {}
        for j, row in enumerate(beat.split('/')):
            for part, leg in zip(('leg', 'leg2'), row.split('|')):
                if leg.strip():
                    a, b = (int(c) for c in leg.split('-'))
                    px.update({(x, first + j): part for x in range(a, b + 1)})
        out.append(px)
    return out


LEGS = {
    man_arms_up: legs(
        53,
        '4-6|7-9/4-6|7-9/4-5|8-9/4-5|9-10/4-5|9-10/4-5|9-10/3-5|8-10/3-5|8-10/3-5|8-10/3-5|8-10/3-5|8-10',
        '4-5|7-8/4-5|7-8/3-4|7-8/2-3|8-9/1-3|8-9/1-3|8-9/2-4|8-10/2-4|8-10/3-5|8-10/3-5|8-10/|8-10',
        '4-6|7-9/4-6|7-9/4-5|8-9/3-4|8-9/3-4|8-9/3-4|8-9/3-5|8-10/3-5|8-10/3-5|8-10/3-5|8-10/3-5|8-10',
        '5-6|8-9/5-6|8-9/5-6|9-10/4-5|10-11/4-5|10-12/4-5|10-12/3-5|9-11/3-5|9-11/3-5|8-10/3-5|8-10/3-5|'),
    woman_twirl: legs(
        57,
        '54-55|58-59/55-56|59-60/55-56|59-60/54-55|58-59/54-55|58-59/53-55|58-60',
        '53-55|58-59/52-54|58-59/52-53|58-59/52-53|58-59/51-53|58-59/|58-60',
        '54-55|57-58/53-54|57-58/53-54|57-58/54-55|58-59/54-55|58-59/53-55|58-60',
        '54-55|57-59/54-55|58-60/54-55|59-60/54-55|59-60/54-55|59-61/53-55|'),
    woman_throw: legs(
        43,
        '16-17|20-21/16-17|21-22/16-17|21-22/16-17|21-22/16-17|20-21/15-17|20-22',
        '16-17|20-21/15-16|20-21/14-15|20-21/15-16|20-21/15-17|20-21/|20-22',
        '16-17|20-21/15-16|20-21/15-16|20-21/15-16|20-21/16-17|20-21/15-17|20-22',
        '16-17|20-21/16-17|21-22/16-17|22-23/16-17|21-22/16-17|20-22/15-17|'),
}

# The arms of the woman at the back, drawn the same way: row by row from the shoulders (or a raised
# hand) down, every span of columns, an r where the rim's light falls. The elbows are out, light shows between arm and body, and the
# hands are at chest height beside her, but for the arm she throws up on the first beat.
def arms(first, *rows):
    out = {}
    for j, row in enumerate(rows):
        for span in row.split():
            a, b = (int(c) for c in span.rstrip('r').split('-')) if '-' in span else [int(span[:-1])] * 2
            out.update({(x, first + j): 'rim' if span[-1] == 'r' else 'arm2' for x in range(a, b + 1)})
    return out


ARMS = {woman_throw: [
    arms(29, '13-14 15r', '13-14 15r', '13-13 14r', '12-12 13r', '12-12 13r', '12-15 23-23 24r',
         '14-16 21-22 24r', '22-22 24r', '22-23', '22-23'),
    arms(34, '12-13 14r 23-23 24r', '12-13 14r 16-17 22-22 24r', '13-13 14r 16-16 22-22 24r', '14-15 22-23', '15-15 22-23'),
    arms(34, '11-12 13r 23-23 24r', '11-12 13r 15-16 21-22 24r', '12-12 13r 15-15 22-22 24r', '13-14 22-23', '14-14 22-23'),
    arms(34, '11-12 13r 23-23 24r', '11-12 13r 15-15 20-22 24r', '12-12 13r 15-15 22-22 24r', '13-14 22-23', '14-14 22-23'),
]}

# (pose, feet x, feet y, scale)
DANCERS = [(man_arms_up, 7.0, 63.0, 0.9), (woman_twirl, 56.5, 63.0, 0.9), (woman_throw, 19.0, 48.0, 0.69)]

TONE = {'leg': '#0D0816', 'leg2': '#0D0816', 'body': '#140C20', 'skirt': '#1A0E24', 'arm': '#120A1E', 'arm2': '#120A1E',
        'rim': '#120A1E', 'hand': '#120A1E', 'head': '#140C1E', 'hair': '#0C0612'}


def dancers_frame(k):
    """The dancers in frame k, nearest last: a {(x, y): part} each, and the tile each stands on."""
    out = []
    for (pose, fx, fy, s) in sorted(DANCERS, key=lambda d: d[2]):
        i, j, _, _ = tile_at(fx + 0.5, fy - 0.5)
        px = dict(LEGS[pose][SEG[k % BAR]])
        px.update(ARMS[pose][SEG[k % BAR]] if pose in ARMS else {})
        px.update(raster(pose(k), fx, fy, s))
        out.append((px, (i, max(0, min(ROWS - 1, j)))))
    return out


OTHER = '#2C1D3E'
RIM_IN, RIM_TOP, RIM_OUT = 0.72, 0.5, 0.32      # the rim's strength: toward the middle, on top, outside


def shade_dancers(figs, k):
    """Colour the dancers: dark tones with a rim in the colour of the tile each stands on, lit
    from below. Above the floor's back edge the rim is strong on the side toward the middle of
    the room and on tops that face up (not the steps of a slanting arm, so an arm keeps a dark
    side), and fainter on the outer side where the shape is wide enough to keep its dark middle
    (never a head's, which would read as a ring); in front of the floor only a faint rim shows,
    as the tiles behind outline the legs already. Of two legs only the one toward the middle is rimmed."""
    out = {}
    for px, (ti, tj) in figs:
        rim = TILE[tile_name(ti, tj, k)][2]
        for (x, y), part in px.items():
            c = TONE[part]
            inward = 1 if x < VX else -1
            toward, away = (x + inward, y), (x - inward, y)
            up = y <= FLOOR_TOP
            if part == ('leg' if inward == 1 else 'leg2'):
                c = OTHER if tj < 2 else c              # the other leg: no rim; at the front a tone lighter
            elif part in ('arm2', 'rim'):
                c = mix(c, rim, RIM_IN) if part == 'rim' else c
            elif toward not in px:
                c = mix(c, rim, RIM_IN if up else 0.3)
            elif up and not any((x + dx, y - 1) in px for dx in (-1, 0, 1)):
                c = mix(c, lit(rim, 1.15), RIM_TOP)          # a top that faces up: heads, shoulders, hands
            elif up and part != 'head' and away not in px and (x + 2 * inward, y) in px:
                c = mix(c, rim, RIM_OUT)
            out[(x, y)] = c
    return out


# ---- the sparkles: spots of light thrown by the ball, drifting slowly across the room

LIFE = 12                # frames a spot shows
DRIFT = 0.45             # px a frame, to the right as the ball turns


def sparkle_paths(v, count, avoid, seed=5):
    """Spots: (x0, y0, first frame, size) each, placed so that no pixel is lit by two spots
    within five frames of each other."""
    rnd = random.Random(seed)
    spots, used = [], {}
    tries = 0
    while len(spots) < count and tries < count * 300:
        tries += 1
        x0, y0 = rnd.uniform(-4, 60), rnd.uniform(0 if v.art else 0, 62)
        ph = rnd.randrange(FRAMES)
        size = 0.5 if rnd.random() < 0.65 else 0.75
        cells, ok = {}, True
        for t in range(LIFE):
            x, y = int(round(x0 + DRIFT * t)), int(round(y0))
            k = (ph + t) % FRAMES
            ring = ((x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
            if any(p in avoid for p in ring) or (not v.art and any(near_calm(*p) for p in ring)):
                ok = False
                break
            for p in ring:
                for kk in used.get(p, ()):
                    if min((kk - k) % FRAMES, (k - kk) % FRAMES) < 5:
                        ok = False
                cells.setdefault(p, []).append(k)
        if not ok:
            continue
        for p, ks in cells.items():
            used.setdefault(p, []).extend(set(ks))
        spots.append((x0, y0, ph, size))
    return spots


def sparkle_light(v, spots, drop=()):
    """Each frame's spots: {(x, y): 0..1}, and which spot lights each pixel {(x, y): {spot}}."""
    out = [dict() for _ in range(FRAMES)]
    who = {}
    for si, (x0, y0, ph, size) in enumerate(spots):
        if si in drop:
            continue
        for t in range(LIFE):
            k = (ph + t) % FRAMES
            env = math.sin(math.pi * (t + 0.5) / LIFE) ** 1.5
            cx, cy = int(math.floor(x0 + DRIFT * t + 0.5)), int(round(y0))
            px = [((cx, cy), env)]
            if size > 0.6:
                px += [((cx + dx, cy + dy), 0.4 * env) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            for (x, y), a in px:
                if a > 0.07 and 0 <= x < N and 0 <= y < N and (v.art or not near_calm(x, y)):
                    out[k][(x, y)] = max(out[k].get((x, y), 0.0), a)
                    who.setdefault((x, y), set()).add(si)
    return out, who


SPOT_C = '#FFF4E2'
# The sparkles kept, by version: the first of the candidates that make no pixel blink too fast, as
# they fell out for the approved picture. Written down, so that a changed dancer moves no sparkle.
GLINTS = {False: [0, 2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 15, 16, 17, 22, 23, 24, 25, 27, 28],
          True: [0, 1, 3, 4, 5, 6, 8, 9, 10, 11, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 27, 28, 30, 34, 38, 39, 42,
                 44, 45, 46, 49, 51, 53, 54, 56, 57, 59, 60, 64, 70]}
HUSHED = {(31, 29), (26, 40), (33, 31), (28, 31), (35, 32),
          (30, 8), (38, 14), (31, 9), (34, 15), (33, 11), (34, 11), (35, 11), (30, 11)}

SPOTS = {False: 20, True: 40}      # the sparkles on the face and in the art version


# L*: our own checks count a smaller swing than the kit's 8, a margin for the palette fitting
# that comes after them
SWING = 4.0


def min_gap():
    """The fewest frames two of a pixel's peaks may be apart at this speed."""
    return int(math.ceil(1000.0 / (mk.BLINK_LIMIT_HZ * SPEED) - 1e-9))


TIE = 4.0            # L*: frames this close to a peak's light count as part of it


def close_peaks(L):
    """Pairs of a pixel's peaks (frames) too close together, measured as the kit measures them
    but leaving a margin: each peak spans the frames round it within TIE of its light (the
    palette fitted later can flatten a near-tie and move the peak to either end), and two peaks
    are as close as the end of one span to the start of the next."""
    import numpy as np
    i0 = int(np.argmin(L))
    pk = sorted((i0 + q) % FRAMES for q in mk.pixel_blinks(L, SWING))
    if len(pk) < 2:
        return []
    spans = []
    for p in pk:
        lo = hi = p
        while hi - p < FRAMES // 2 and L[(hi + 1) % FRAMES] >= L[p] - TIE:
            hi += 1
        while p - lo < FRAMES // 2 and L[(lo - 1) % FRAMES] >= L[p] - TIE:
            lo -= 1
        spans.append((p, lo, hi))
    out = []
    first = tuple(q + FRAMES for q in spans[0])
    for (a, alo, ahi), (b, blo, bhi) in zip(spans, spans[1:] + [first]):
        if min(b - a, blo - ahi) < min_gap():
            out.append((a, b))
    return out


def hold_fast(frames, rounds=6, only=None):
    """Make a layer blink-safe on its own: where a pixel's light peaks twice too close together,
    the dip between the two peaks is filled with the brighter peak's colour, so it holds its
    light instead of flickering. frames: a {(x, y): colour} per frame, edited in place."""
    import numpy as np
    keys = set.intersection(*[set(f) for f in frames])
    for p in (keys if only is None else keys & set(only)):
        for _ in range(rounds):
            seq = [frames[k][p] for k in range(FRAMES)]
            arr = np.array([[mk.rgb(c) for c in seq]], np.uint8).reshape(FRAMES, 1, 1, 3)
            L = mk.lightness(list(arr))[:, 0, 0]
            close = close_peaks(L)
            if not close:
                break
            a, b = close[0]
            src = seq[a % FRAMES] if L[a % FRAMES] >= L[b % FRAMES] else seq[b % FRAMES]
            for kk in range(a + 1, b):
                frames[kk % FRAMES][p] = src
    return frames


def too_fast(comp):
    """The pixels of a composed picture (a {(x, y): colour} per frame) that would blink faster
    than the kit allows, measured as blink_report measures a scene."""
    import numpy as np
    arr = np.zeros((FRAMES, N, N, 3), np.uint8)
    for k, f in enumerate(comp):
        for (x, y), c in f.items():
            if 0 <= x < N and 0 <= y < N:
                arr[k, y, x] = mk.rgb(c)
    L = mk.lightness(list(arr))
    out = []
    for y in range(N):
        for x in range(N):
            if close_peaks(L[:, y, x]):
                out.append((x, y))
    return out


# A single quick flicker: a pixel that goes on, off and on again (or off, on and off) within
# less than half a second, counted as the library's flicker check counts it: a change of 12 or
# more in luma, a change back, and a change again. Our own check counts every threshold from 8
# to 16, a margin for the palette fitted afterwards, which moves a pixel's luma a little.
GUARD_DELTAS = range(8, 17)


def luma(c):
    r, g, b = mk.rgb(c)
    return 0.299 * r + 0.587 * g + 0.114 * b


def turns(seq, delta):
    """The frames where a pixel's luma (a list, one a frame) goes on or off: (frame, +1 or -1) for
    each change of `delta` or more whose direction differs from the last one counted."""
    n = len(seq)
    out = []
    for k in range(n):
        d = seq[(k + 1) % n] - seq[k]
        if abs(d) >= delta and (not out or out[-1][1] != (d > 0)):
            out.append((k, d > 0))
    if len(out) >= 2 and out[0][1] == out[-1][1]:
        out = out[1:]
    return out


def quick_cycle(seq):
    """A cycle too quick in a pixel's luma, as the frames of its three changes (the change from
    frame k to k + 1 counted at k; the last may run past the loop's end), or None."""
    n = len(seq)
    for delta in GUARD_DELTAS:
        t = turns(seq, delta)
        if len(t) < 3:
            continue
        ks = [k for k, _ in t] + [k + n for k, _ in t]
        for i in range(len(t)):
            if ks[i + 2] - ks[i] < min_gap():
                return ks[i], ks[i + 1], ks[i + 2]
    return None


def hold_quick(frames, rounds=8):
    """Take every quick flicker out of a layer on its own: where a pixel changes, changes back
    and changes again too soon, the short spell between the second and third change keeps the
    colour it had before the second, so the pixel holds instead of flickering. frames: a
    {(x, y): colour} per frame, edited in place."""
    keys = set.intersection(*[set(f) for f in frames])
    for p in keys:
        for _ in range(rounds):
            seq = [luma(frames[k][p]) for k in range(FRAMES)]
            q = quick_cycle(seq)
            if not q:
                break
            _, b, c = q
            src = frames[b % FRAMES][p]
            for kk in range(b + 1, c + 1):
                frames[kk % FRAMES][p] = src
    return frames


def quick_flickers(comp):
    """The pixels of a composed picture (a {(x, y): colour} per frame) with a quick flicker."""
    import numpy as np
    arr = np.zeros((FRAMES, N, N, 3), float)
    for k, f in enumerate(comp):
        for (x, y), c in f.items():
            if 0 <= x < N and 0 <= y < N:
                arr[k, y, x] = mk.rgb(c)
    lum = arr[..., 0] * 0.299 + arr[..., 1] * 0.587 + arr[..., 2] * 0.114
    steps = np.abs(np.roll(lum, -1, axis=0) - lum).max(axis=0)
    out = []
    for y, x in zip(*np.nonzero(steps >= min(GUARD_DELTAS))):
        if quick_cycle([float(v) for v in lum[:, y, x]]):
            out.append((int(x), int(y)))
    return out


def unsafe(comp):
    """Every pixel of a composed picture that blinks too fast over the loop or flickers once too
    quickly."""
    return set(too_fast(comp)) | set(quick_flickers(comp))


# A flicker as the library's check counts it needs three changes in a row, one a frame, each the
# other way from the last. The palette fitted after painting can turn a change of a few luma into
# one of 12 or more, so the composed picture is held still wherever its luma zigzags over three
# steps in a row by even ZIG luma; and HOLDS carries what the fitted scenes of an earlier pass
# still showed: for each version, pixel -> frames that repeat the frame before.
ZIG = 1.0
HOLDS = {False: {}, True: {}}


def zigzag(seq, low):
    """The first step k (from frame k to k + 1) that starts three changes in a row of `low` or
    more luma, each the other way from the last, or None."""
    n = len(seq)
    d = [seq[(k + 1) % n] - seq[k] for k in range(n)]
    for k in range(n):
        a, b, c = d[k], d[(k + 1) % n], d[(k + 2) % n]
        if min(abs(a), abs(b), abs(c)) >= low and (a > 0) != (b > 0) and (b > 0) != (c > 0):
            return k
    return None


def steady(comp, holds):
    """Hold a composed picture still where it would flicker: each frame in `holds` repeats the
    frame before, then wherever the luma still zigzags, the frame after the zig repeats the one
    before it, until none is left. Returns the changed colours, a {(x, y): colour} per frame."""
    over = [dict() for _ in range(FRAMES)]
    for p in comp[0]:
        seq = [comp[k][p] for k in range(FRAMES)]
        orig = list(seq)
        for k in sorted(holds.get(p, ())):
            seq[k % FRAMES] = seq[(k - 1) % FRAMES]
        for _ in range(3 * FRAMES):
            k = zigzag([luma(c) for c in seq], ZIG)
            if k is None:
                break
            seq[(k + 2) % FRAMES] = seq[(k + 1) % FRAMES]
        for k in range(FRAMES):
            if seq[k] != orig[k]:
                over[k][p] = seq[k]
    return over


def scene_flickers(scene, delta=10):
    """In a written scene (its fitted colours), each pixel's frames that must repeat the frame
    before so no three changes of `delta` luma or more come in a row: {(x, y): {frame}}."""
    import numpy as np
    fr = mk.render_frames(dict(scene, device_text=[]))
    lum = np.array([f[..., 0] * 0.299 + f[..., 1] * 0.587 + f[..., 2] * 0.114 for f in fr], float)
    out = {}
    for y in range(N):
        for x in range(N):
            k = zigzag(list(lum[:, y, x]), delta)
            if k is not None:
                out[(x, y)] = {(k + 2) % FRAMES}
    return out


# ---- the picture

def paint(v):
    mk.backdrop(v, mk.WALL)
    cx, cy, R = BALL_ART if v.art else BALL_FACE
    # the beams' haze, still, in the backdrop
    if v.art:
        beams = {}
        for (lx, ly) in LAMPS:
            for p, s in beam((lx, ly), (cx, cy), 1.0, 1.7 * R).items():
                beams[p] = max(beams.get(p, 0.0), s)
        for (x, y), s in beams.items():
            if y < FLOOR_TOP:
                p = v.back.get(x, y)
                v.back.put(x, y, C(mix(p[1], '#F4D8C8', 0.4 * s)))
        lamps(v)
        truss(v)
    # the rod the ball hangs from, and its cap
    top = int(cy - R)
    for y in range(TRUSS[1] + 2 if v.art else 26, top + 1):
        if v.free(32, y):
            v.base.put(32, y, C('#2E2A40'))
    for x in (31, 32, 33):
        v.base.put(x, top + 1, C('#4A4660' if x == 32 else '#2A2638'))

    floors = [floor_frame(k) for k in range(FRAMES)]
    hazes = [haze_frame(v, k) for k in range(FRAMES)]
    balls, flares = zip(*[ball_frame(cx, cy, R, k) for k in range(FRAMES)])
    balls = list(balls)
    for _ in range(4):
        hold_quick(balls)
        hold_fast(balls)
        if not unsafe([dict(b) for b in balls]):
            break
    # the rays, in the air over the wall and, fainter, over the floor
    for k in range(FRAMES):
        for (x, y), a in rays(v, cx, cy, R, k).items():
            if (x, y) in balls[k] or (not v.art and near_calm(x, y)) or not (0 <= x < N and 0 <= y < N):
                continue
            if y >= FLOOR_TOP:
                floors[k][(x, y)] = mix(floors[k][(x, y)], RAY_C, 0.55 * a)
            else:
                b = hazes[k].get((x, y)) or v.base.get(x, y) or v.back.get(x, y)
                b = b if isinstance(b, str) else b[1]
                hazes[k][(x, y)] = mix(b, RAY_C, a)
    under0 = {p: c[1] for p, c in v.back.px.items()}
    dancers = [shade_dancers(dancers_frame(k), k) for k in range(FRAMES)]

    def under(k):
        u = dict(under0)
        u.update({p: c[1] for p, c in v.base.px.items()})
        u.update(hazes[k])
        u.update(floors[k])
        u.update(dancers[k])
        return u

    ball_px = set().union(*[set(b) for b in balls])
    spots = sparkle_paths(v, 3 * SPOTS[v.art], ball_px)
    unders = [under(k) for k in range(FRAMES)]
    star_light = [stars(flares[k]) for k in range(FRAMES)]

    hushed = HUSHED      # pixels where a glint's star arms would make the light blink too fast

    def sparkle_frames(drop):
        light, who = sparkle_light(v, spots, drop)
        out = []
        for k in range(FRAMES):
            u = unders[k]
            f = {}
            for (x, y), a in list(light[k].items()) + [(p, -a) for p, a in star_light[k].items() if p not in hushed]:
                if ((x, y) in balls[k] and a > 0) or not (0 <= x < N and 0 <= y < N):
                    continue
                a = abs(a)
                if not v.art and near_calm(x, y):
                    continue
                on_floor = (x, y) in floors[k] and (x, y) not in dancers[k]
                a2 = a * (0.5 if on_floor else 0.75 if (x, y) in dancers[k] else 1.0)
                f[(x, y)] = mix(f.get((x, y), balls[k].get((x, y)) or u.get((x, y), '#000000')), SPOT_C, min(1.0, a2))
            out.append(f)
        return out, who

    def composed(sp):
        comp = []
        for k in range(FRAMES):
            c = dict(unders[k])
            c.update(balls[k])
            c.update(sp[k])
            comp.append(c)
        return comp

    already = unsafe(composed([{}] * FRAMES))
    v.already = sorted(already)
    keep = GLINTS[v.art]
    drop = set(range(len(spots))) - set(keep)
    sparkle, who = sparkle_frames(drop)
    comp = composed(sparkle)
    # hold still whatever would still flicker once, in the sparkles' layer, the top one; a hold
    # can move a pixel's peak a frame, so check the loop's rate again, and steady again after
    base = [dict(f) for f in comp]
    work = [dict(f) for f in comp]
    for _ in range(4):
        over = steady(work, HOLDS[v.art])
        for k in range(FRAMES):
            work[k].update(over[k])
        near = set(too_fast(work)) - already
        if not near:
            break
        hold_fast(work, only=near)
    held = 0
    for k in range(FRAMES):
        for p, c in work[k].items():
            if c != base[k][p]:
                sparkle[k][p] = c
                held += 1
    comp = composed(sparkle)
    v.held = held
    v.comp = comp
    # near_limit: pixels our own check, stricter than the kit's, still finds near 2 Hz
    v.notes = dict(spots=len(keep), hushed=len(hushed), near_limit=sorted(unsafe(comp) - already)[:12],
                   already=len(already))

    v.anim('haze', hazes, role='light', lit=False)
    v.anim('floor', floors, role='light', lit=False)
    v.anim('ball', list(balls), role='light', lit=False)
    v.anim('dancers', dancers, lit=False)
    v.anim('sparkle', sparkle, role='light', lit=False)


# ---- review sheets

OUT = os.path.join(mk.DESIGNS, SLUG)


def rendered(art=False):
    import json
    path = os.path.join(OUT, 'art', 'scene.json') if art else os.path.join(OUT, 'scene.json')
    with open(path) as fh:
        sc = json.load(fh)
    return mk.render_frames(sc)


def moments(frames=(0, 5, 10, 15), name='zoom-moments.png', art=False, scale=8, cols=None):
    from PIL import Image
    fr = rendered(art)
    cols = cols or len(frames)
    rows = (len(frames) + cols - 1) // cols
    s = 64 * scale
    out = Image.new('RGB', (cols * (s + 8) - 8, rows * (s + 8) - 8), (40, 40, 40))
    for i, k in enumerate(frames):
        im = Image.fromarray(fr[k].astype('uint8')).resize((s, s), Image.NEAREST)
        out.paste(im, ((i % cols) * (s + 8), (i // cols) * (s + 8)))
    p = os.path.join(OUT, name)
    out.save(p)
    return p


def crop(box, frames=tuple(range(FRAMES)), name='zoom-crop.png', scale=12, art=False, cols=10):
    from PIL import Image
    fr = rendered(art)
    x0, y0, x1, y1 = box
    w, h = (x1 - x0 + 1) * scale, (y1 - y0 + 1) * scale
    rows = (len(frames) + cols - 1) // cols
    out = Image.new('RGB', (cols * (w + 6) - 6, rows * (h + 6) - 6), (60, 60, 60))
    for i, k in enumerate(frames):
        im = Image.fromarray(fr[k][y0:y1 + 1, x0:x1 + 1].astype('uint8')).resize((w, h), Image.NEAREST)
        out.paste(im, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
    p = os.path.join(OUT, name)
    out.save(p)
    return p


# the calm dark behind the clock stays exact when the colours are fitted to the palette
KEEP = sorted({mk.stops_colour(mk.SKY_TOP, y).upper() for y in range(mk.SKY_TOP[-1][0] + 1)})


# The approved picture's palette: the middle of each of its colours (red, green, blue), beside
# KEEP. Every colour goes to the nearest, as the fit that found them did, so a change to one
# figure leaves every other pixel as it was.
PALETTE = """
29.6 19.5 48.5, 254.4 254.3 254.4, 188.9 141.1 77.7, 90.3 88.5 115.4, 85.0 168.3 167.2, 132.4 70.2 19.9, 191.3
52.6 150.4, 186.3 185.9 208.7, 116.2 76.2 197.7, 16.4 89.9 100.0, 56.0 48.4 72.3, 129.7 29.6 105.3, 142.9 142.3
155.0, 82.1 40.4 21.8, 13.2 8.2 22.2, 81.2 45.1 155.2, 247.2 99.8 193.9, 74.0 16.6 65.9, 172.8 100.8 38.4, 162.0
124.0 244.0, 232.3 208.5 169.3, 74.3 72.3 97.6, 129.4 74.6 123.8, 35.7 124.0 132.6, 85.9 62.4 43.9, 16.7 50.6
65.8, 42.8 21.5 80.8, 139.9 107.2 73.9, 43.4 21.2 20.8, 43.2 73.6 81.1, 89.4 44.2 81.3, 109.0 62.1 106.4, 228.3
164.4 86.6, 234.1 233.9 247.0, 198.4 171.4 144.4, 106.7 80.0 154.9, 62.5 32.7 116.8, 123.7 65.8 46.0, 98.1 196.0
196.6, 112.6 114.8 130.7, 73.8 128.2 138.7, 157.0 48.6 127.6, 227.7 82.2 178.7, 130.5 100.0 191.2, 163.4 137.7
114.3, 44.8 31.2 62.0, 188.8 79.4 152.2, 71.9 44.3 78.8, 24.7 14.7 36.5, 148.0 28.2 117.2, 64.3 31.5 25.9, 253.3
243.1 223.2, 35.1 32.3 47.4, 56.6 151.6 160.9, 42.0 96.0 115.6, 101.7 50.8 13.8, 148.8 108.8 230.0, 88.4 58.0
90.6, 39.4 79.5 104.3, 9.7 19.8 32.2, 159.1 103.4 65.0, 59.9 13.4 55.1, 35.6 17.4 66.5, 162.2 161.8 182.1, 230.1
220.7 209.4, 68.9 51.8 97.9, 34.8 23.2 46.4, 185.6 121.8 53.9, 203.2 131.0 59.8, 120.2 77.8 111.8, 20.2 38.9
56.6, 79.2 46.0 136.0, 119.1 173.2 178.2, 109.3 21.8 90.6, 31.2 58.7 80.9, 149.8 79.3 133.4, 170.6 114.2 79.0,
141.2 78.1 105.4, 26.3 22.8 40.2, 94.0 79.6 98.4, 139.5 81.7 51.2, 213.6 142.9 181.4, 19.4 10.9 30.9, 89.4 145.9
162.0, 11.8 70.6 80.8, 58.0 115.7 131.3, 149.0 81.4 26.5, 24.4 108.7 119.8, 34.8 9.0 35.5, 128.8 88.6 211.2,
62.5 39.7 73.5, 217.8 217.5 232.7, 110.8 70.1 176.9, 92.6 57.6 149.3, 113.4 87.0 130.8, 204.2 181.9 160.8, 94.0
48.8 38.2, 96.3 64.4 97.4, 45.6 135.5 142.6, 92.5 18.9 78.2, 180.6 43.4 142.0, 70.3 35.0 14.4, 205.8 63.2 161.4,
52.6 27.1 94.3, 120.4 67.1 97.1, 107.6 78.3 54.8, 79.3 50.3 86.6, 63.2 44.2 34.8, 105.4 89.4 105.9, 76.2 63.0
84.3, 121.4 86.3 183.5, 165.0 199.4 206.5, 33.2 52.8 63.0, 126.8 111.0 97.4, 9.3 43.0 53.2, 112.6 57.2 40.5,
129.1 127.4 142.8, 146.0 65.2 127.3, 67.3 103.8 109.9, 63.3 28.6 56.7, 175.2 174.6 190.9, 54.5 90.8 104.0, 104.3
74.0 123.2, 48.9 78.0 89.6, 93.2 66.7 51.6, 65.4 159.4 162.6, 22.1 11.9 42.3, 68.4 36.1 130.3, 122.0 70.2 118.8,
202.6 202.1 217.9, 181.2 71.3 145.9, 198.6 111.0 165.1, 137.0 49.4 117.9, 96.4 27.1 87.0, 54.1 35.9 68.2, 37.1
24.9 56.9, 132.6 80.0 113.3, 89.7 62.6 106.1, 99.7 65.1 160.8, 114.8 92.7 160.2, 120.8 62.3 17.2, 124.1 83.4
119.0, 23.0 10.9 19.2, 149.7 105.8 138.2, 33.8 70.7 94.7, 85.3 70.9 91.1, 189.5 114.0 46.6, 189.4 134.0 61.5,
226.3 180.3 131.3, 75.8 38.9 35.6, 75.8 120.3 125.8, 194.9 141.6 100.4, 65.7 34.4 103.6, 200.0 148.7 73.0, 57.1
27.3 13.4, 167.2 159.9 162.4, 34.0 16.3 16.4, 109.0 76.9 117.3, 198.7 190.6 189.2, 130.3 68.8 107.1, 14.0 32.2
45.6, 106.6 65.9 188.5, 126.2 86.2 192.4, 105.6 69.2 102.2, 136.5 90.7 126.9, 118.0 26.7 99.0, 66.3 54.6 78.1,
112.8 73.8 107.9, 106.6 59.5 91.2, 101.1 56.7 100.5, 28.1 45.0 66.3, 128.3 111.7 124.6, 49.4 39.3 64.6, 213.4
203.0 192.8, 11.4 62.8 73.8, 64.7 44.3 86.2, 48.1 11.6 45.8, 112.9 100.3 115.9, 50.6 27.3 82.2, 81.9 34.9 74.6,
186.9 66.7 153.9, 174.1 112.7 45.6, 54.4 27.6 106.7, 13.7 81.1 91.7, 32.1 21.4 47.3, 100.6 161.4 167.2, 116.9
66.1 112.5, 187.4 178.9 175.2, 121.2 102.9 86.3, 27.9 17.6 51.1, 64.5 122.3 137.8, 150.0 149.1 172.7, 139.4 70.4
116.7, 86.6 55.3 96.4, 145.4 39.4 118.8, 10.4 5.2 18.0, 177.9 127.2 86.3, 162.6 97.8 34.2, 13.1 25.0 38.8, 79.4
133.6 153.1, 118.6 75.9 128.9, 191.7 160.4 128.9, 166.2 149.1 147.9, 98.0 68.7 111.7, 173.9 55.9 143.8, 49.0
104.6 122.0, 52.0 144.8 152.3, 169.0 130.0 249.6, 251.1 246.2 239.4, 102.6 79.9 142.1, 153.4 96.6 59.2, 96.2
52.0 87.4, 40.1 60.5 72.9
"""
# the few colours halfway between two of them, which the figures above round to the other
HALFWAY = {'#141D29': '#0D1927', '#1D1433': '#1C1233', '#1F1535': '#1C1233', '#211735': '#20152F',
            '#251217': '#2B1515', '#322645': '#362444', '#322746': '#362444', '#323949': '#383048',
            '#332240': '#312741', '#362D42': '#312741', '#382849': '#362444', '#3F2F4A': '#383048',
            '#463359': '#453462', '#474758': '#4A4862', '#49395B': '#453462', '#4A4957': '#4A4862',
            '#4C3151': '#4F3257', '#4E395D': '#573760', '#534157': '#4C3F54', '#5E4569': '#624570',
            '#5E485F': '#5E5062', '#5F3A5A': '#603457', '#613D59': '#603457', '#67476C': '#624570',
            '#6B3F64': '#6D3E6A', '#72A8A5': '#65A1A7', '#7A4D77': '#7A4677', '#7C5583': '#715783',
            '#835879': '#7C5377', '#864A62': '#82456B', '#875181': '#885B7F', '#8A4D74': '#8B4675',
            '#8B7984': '#80707D'}


def fitted(v):
    """Move every colour of a painted version to the palette."""
    import numpy as np
    inks = np.array([[float(a) for a in c.split()] for c in PALETTE.split(',')])
    seen = dict(HALFWAY, **{c: c for c in KEEP})

    def ink(c):
        if c.upper() not in seen:
            seen[c.upper()] = mk.hexc(inks[np.argmin(((inks - np.array(mk.rgb(c), float)) ** 2).sum(1))])
        return seen[c.upper()]
    for plane in (v.back, v.base):
        for p, c in plane.px.items():
            plane.px[p] = C(ink(c[1]))
    for _, frames, _ in v.anims:
        for f in frames:
            for p in f:
                f[p] = ink(f[p])


def paint_noted(v):
    paint(v)
    fitted(v)
    print('art' if v.art else 'face', 'sparkles:', v.notes, 'unsafe before the sparkles:', v.already,
          'pixel-frames held:', v.held)


def build():
    """Build, then read the fitted scenes back: while either still has three changes in a row
    somewhere, hold those frames too and build again."""
    import json
    for rnd in range(5):
        mk.build(SLUG, paint_noted, META, n=FRAMES, speed_ms=SPEED, keep=KEEP)
        found = 0
        for art in (False, True):
            path = os.path.join(OUT, 'art', 'scene.json') if art else os.path.join(OUT, 'scene.json')
            with open(path) as fh:
                more = scene_flickers(json.load(fh))
            for p, ks in more.items():
                HOLDS[art].setdefault(p, set()).update(ks)
            found += len(more)
        print(f'pass {rnd + 1}: {found} pixel(s) in the fitted scenes still change three times in a row')
        if not found:
            break


if __name__ == '__main__':
    build()
    if '--quick' not in sys.argv:
        print(moments(frames=(0, 2, 5, 7), name='zoom-beats.png', cols=2))          # a bar's four beats
        print(moments(frames=(0, 2, 5, 7), name='zoom-beats-art.png', art=True, cols=2))
        print(crop((20, 25, 44, 46), name='zoom-ball.png', scale=8, cols=10))      # the ball's whole loop
        print(crop((0, 26, 63, 63), frames=(0, 1, 2, 5, 7, 10), name='zoom-dancers.png', scale=6, cols=3))
        print(crop((0, 44, 63, 63), frames=tuple(range(10)), name='zoom-floor.png', scale=5, cols=5))
