"""taiko-drums: Taiko, the fifth of Music III: Summer Festival. A summer festival courtyard at dusk: a warm sky
from deep blue to violet, rose and apricot over a low tiled roof line, a plain roofed timber gate of our own at
the side, and strings of round paper lanterns, red and white, with plain bands and ribs and no marks. In the
middle stands the great drum, an o-daiko: a lacquered barrel on a tall wooden stand of upright legs and level
rails, its pale skin turned towards us at an angle, a ring of iron studs round it. Beside it, facing the skin,
stands the drummer in a sleeveless indigo happi coat with a white collar band, a mustard sash, dark trousers,
white tabi and a twisted white headband, both bachi raised high over the head and the body arched like a bow.
At each side a smaller drum on a slanted stand has a player of its own. In the crowd before the stage a small
child in a pale summer yukata rides on someone's shoulders, holding a little hand drum and its stick.

The story, once a loop: frame 0 shows the drummer at the top of the swing, both sticks high, every lantern still.
The sticks come down together onto the skin: a broad soft ring of lighter colour spreads over the skin for a few
frames, the lanterns swing once, out and back, and the side drummers answer, one and then the other. Four great
strokes build, each with the body bending lower. Then a held silence, arms high, and a final double stroke. The
child's little drum always comes one beat late (once into the silence itself). The drummer rises again to where
the loop began.

How it keeps calm: everything steps on the shared beat of three frames (two that may change, one that holds), so
no pixel goes on, off and on again within half a second. A strike is shown by the pose, the ring on the skin and
the lanterns' swing, never by a flash. On the face nothing at x 10-54 above row 28 changes: the sky stays still
behind the clock, the lanterns that sway hang under the roof's eaves below row 28 or in the side columns, and the
drum and drummers stand below. The art version raises the great drum and the drummer larger into the sky and
hangs two strings of lanterns across the top."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, stops_colour  # noqa: E402

SLUG = 'taiko-drums'
FRAMES = 48
SPEED = 200
STEPS = 32                          # the beat's distinct moments in a loop
META = {"title": "Taiko", "category": "creative",
        "description": "A taiko drummer raises both sticks over a great drum in a summer festival courtyard at "
                       "dusk, paper lanterns swaying with each beat. #taiko #festival #pixelart"}

# A warm summer dusk, top to bottom as (row, colour): deep blue behind the clock, violet, then rose and apricot
# low over the roof line.
SKY = [(0, '#121840'), (10, '#1C1E4E'), (20, '#2C265A'), (27, '#3E2C62'), (31, '#6A3C68'), (35, '#A45468'),
       (40, '#D8786A'), (48, '#F0A070')]
ART_SKY = [(0, '#121840'), (10, '#22225A'), (18, '#3C2C66'), (24, '#68406E'), (29, '#A0566C'), (34, '#D47A6C'),
           (40, '#EEA272'), (48, '#F6BE84')]

# The story, on the 32 moments of a loop: the four great strokes, the held silence, the final double stroke.
HITS = (4, 8, 12, 16, 24, 26)
DEPTH = {4: 0.0, 8: 0.4, 12: 0.75, 16: 1.0, 24: 0.2, 26: 0.2}   # how low the body bends at each stroke
SILENCE = (18, 22)
CHILD_HITS = tuple(h + 2 for h in HITS)                            # the little drum, one beat late


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


def over(im, mask, c, a=1.0):
    """Paint colour c where mask is set, at opacity a (a number or an array)."""
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + np.asarray(c) * m


def screen(im, c, a):
    a = np.clip(a, 0, 1)[..., None] if isinstance(a, np.ndarray) else a
    return 1 - (1 - im) * (1 - c * a)


def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


def ell(x, y, a, b):
    return ((CX - x) / a) ** 2 + ((CY - y) / b) ** 2 <= 1


def seg(x0, y0, x1, y1, w):
    vx, vy = x1 - x0, y1 - y0
    u = np.clip(((CX - x0) * vx + (CY - y0) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
    return np.hypot(CX - x0 - u * vx, CY - y0 - u * vy) <= w / 2


def poly(points):
    inside = np.zeros((N, N), bool)
    for (xa, ya), (xb, yb) in zip(points, points[1:] + points[:1]):
        cross = ((ya > CY) != (yb > CY))
        xs = xa + (CY - ya) * (xb - xa) / np.where(yb == ya, 1e-6, yb - ya)
        inside ^= cross & (CX < xs)
    return inside


def edge(m, dx, dy):
    """The pixels of a mask with nothing of it at (dx, dy) from them."""
    nb = np.zeros_like(m)
    ys, xs = slice(max(0, -dy), N - max(0, dy)), slice(max(0, -dx), N - max(0, dx))
    yd, xd = slice(max(0, dy), N - max(0, -dy)), slice(max(0, dx), N - max(0, -dx))
    nb[ys, xs] = m[yd, xd]
    return m & ~nb


def tops(m):
    return edge(m, 0, -1)


def put(im, x, y, c, a=1.0):
    x, y = int(math.floor(x)), int(math.floor(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + np.asarray(c) * a


# ---- where things stand, for each version

LAYOUT = {
    False: dict(sky=SKY, roof=(30, 33), ground=57, crowd=59,
                drum=dict(cx=37.5, cy=43.6, a=4.8, b=8.0, far=12.0, rise=-.8, stand=57),
                drummer=dict(x=23.0, y=57.0, s=.98),
                sides=[dict(x=4.5, y=56.0, s=.7, dir=1, drum=(11.4, 49.6)),
                       dict(x=60.0, y=56.0, s=.7, dir=-1, drum=(53.2, 49.6))],
                gate=None,
                strings=[dict(pts=[(-2, 29.0), (66, 29.0)], sag=1.6, xs=(3.5, 10.5, 28.0, 54.0, 60.0))],
                sidestrings=True,
                child=(47.0, 57.5)),
    True: dict(sky=ART_SKY, roof=(29, 32), ground=58, crowd=60,
               drum=dict(cx=38.0, cy=42.0, a=5.8, b=10.0, far=14.0, rise=-1.0, stand=58),
               drummer=dict(x=21.0, y=59.0, s=1.36),
               sides=[dict(x=4.0, y=57.0, s=.74, dir=1, drum=(11.6, 50.0)),
                      dict(x=60.5, y=57.0, s=.74, dir=-1, drum=(53.0, 50.0))],
               gate=(1.0, 16.0, 26.0),
               strings=[dict(pts=[(-2, .0), (66, 2.0)], sag=4.0, xs=(3.0, 10.5, 18.0, 25.5, 33.0, 40.5, 48.0, 55.5)),
                        dict(pts=[(-2, 11.0), (66, 7.0)], sag=6.0, xs=(4.0, 29.0, 36.5, 44.0, 51.5, 59.0))],
               sidestrings=False,
               child=(47.0, 58.0)),
}


# ---- the sky, the roof line, the gate and the courtyard

def sky(art):
    stops = LAYOUT[art]['sky']
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    return im


def roofline(im, art):
    """A long low building behind the courtyard: a dark tiled roof with a pale ridge line and a lit eave, a plaster
    wall under it in the lanterns' warm light, timber posts and a dark wooden skirting."""
    r0, r1 = LAYOUT[art]['roof']
    ground = LAYOUT[art]['ground']
    roof = (CY > r0) & (CY <= r1 + 1)
    im = over(im, roof, col('#2A2236'))
    im = over(im, roof & (CY <= r0 + 1), col('#6A4E62'))                 # the ridge, lit by the sky
    for x in range(1, N, 3):                                               # tile rows: faint vertical joints
        im = over(im, roof & (np.abs(CX - x - .5) < .5) & (CY > r0 + 1), col('#211A2C'), .7)
    im = over(im, (CY > r1 + 1) & (CY <= r1 + 2), col('#4A3030'))         # the eave's shadow
    wall = (CY > r1 + 2) & (CY <= ground)
    u = np.clip((CY - r1 - 2) / (ground - r1 - 2), 0, 1)
    wc = col('#845A62')[None, None, :] * (1 - u[..., None]) + col('#4E3440')[None, None, :] * u[..., None]
    im = np.where(wall[..., None], wc, im)
    for x in ((6, 17, 28, 39, 50, 61) if art else (6, 29, 61)):
        im = over(im, wall & (np.abs(CX - x - .5) <= 1), col('#36202A'))
        im = over(im, wall & (np.abs(CX - x) <= .5), col('#54343A'))
    skirt = (CY > ground - 7) & (CY <= ground)
    im = over(im, skirt, col('#3A2228'))
    im = over(im, skirt & (CY <= ground - 6), col('#5A3A38'))
    return im


def gate(im, art):
    """A plain roofed gate of timber: two posts, a lintel, a small tiled roof with eaves, and its doors open on a warm
    lit lane beyond. No crossbeam runs past the posts: it is a gate, not a shrine's gateway."""
    g = LAYOUT[art]['gate']
    if g is None:
        return im
    x0, x1, top = g
    ground = LAYOUT[art]['ground']
    lane = (CX > x0 + 2) & (CX <= x1 - 1) & (CY > top + 7) & (CY <= ground - 6)
    im = over(im, lane, col('#D49A6E'))
    im = over(im, lane & (CY > ground - 11), col('#A87058'))
    for px in (x0 + 1, x1 - 1):                                           # the posts
        p = (np.abs(CX - px - .5) <= 1) & (CY > top + 4) & (CY <= ground - 6)
        im = over(im, p, col('#3A2018'))
        im = over(im, p & (CX < px + .5), col('#6A3E28'))
    im = over(im, (CX > x0) & (CX <= x1 + 1) & (CY > top + 5) & (CY <= top + 7), col('#4A2A1E'))   # the lintel
    im = over(im, (CX > x0) & (CX <= x1 + 1) & (CY > top + 5) & (CY <= top + 6), col('#7A4A30'))
    roof = poly([(x0 - 2.5, top + 5.2), (x1 + 3.5, top + 5.2), (x1 + 1.0, top + 1.0), (x0 + 0.0, top + 1.0)])
    im = over(im, roof, col('#2A2236'))
    im = over(im, tops(roof), col('#7A5A6A'))
    im = over(im, roof & (CY > top + 4.2), col('#3E3046'))
    # the open doors, folded back against the posts
    for px, w in ((x0 + 2.5, 1), (x1 - 2.5, 1)):
        im = over(im, (np.abs(CX - px - .5) <= .5 * w) & (CY > top + 7) & (CY <= ground - 6), col('#5A3424'))
    return im


def courtyard(im, art):
    """The stage's plank floor and its dark front edge, where the crowd stands."""
    ground = LAYOUT[art]['ground']
    floor = (CY > ground - 1) & (CY <= ground + 1)
    im = over(im, floor, col('#B07A4C'))
    im = over(im, floor & (CY > ground), col('#7A4C32'))
    front = CY > ground + 1
    im = over(im, front, col('#2E1C20'))
    return im


# ---- paper lanterns

LANTERN = {  # body core, body edge, band, cap
    'red': ('#FF9A60', '#D8402C', '#9C2424', '#2A1418'),
    'white': ('#FFF6DC', '#EAC896', '#B88A60', '#2A1418'),
}


def swing_at(t, i):
    """A lantern's swing after each stroke: out a pixel and back, the far ones a step later. 0 or 1."""
    for h in HITS:
        s = t - h - (i % 2)
        if 1 <= s <= 2:
            return 1
    return 0


def lantern(im, x, y, kind, dx=0):
    """A round paper lantern, 4 wide and 5 tall, hung from (x, y): a dark cap, a glowing body with a pale core and
    a soft edge, a plain band across it and faint ribs, a dark foot. dx: its swing, the cord following it."""
    core, rim, band, cap = (col(c) for c in LANTERN[kind])
    xb = x + dx
    halo = np.clip(1 - np.hypot(CX - xb - .5, CY - y - 3.5) / 5.0, 0, 1) ** 1.6 * .28
    im = screen(im, col('#FFB070'), halo)
    put(im, x, y, col('#2A1418'))
    for q in (-1, 0):
        put(im, xb + q + 1, y + 1, cap)
    rows = [(-1, 2), (-2, 2), (-2, 2), (-1, 2)]
    for j, (a, b) in enumerate(rows):
        for q in range(a, b):
            c = core if a + 1 <= q < b - 1 else rim
            if j == 2:
                c = band if a + 1 <= q < b - 1 else band * .8
            put(im, xb + q + 1, y + 2 + j, c)
    put(im, xb - .5 + 1, y + 2, rim * .95)
    put(im, xb + 1 - 1, y + 3, (core + rim) / 2)           # a faint rib on the near side
    for q in (-1, 0):
        put(im, xb + q + 1, y + 6, cap)
    return im


def string_points(s):
    (xa, ya), (xb, yb) = s['pts']

    def wire_y(x):
        u = (x - xa) / (xb - xa)
        return ya + (yb - ya) * u + s['sag'] * 4 * u * (1 - u)
    return wire_y


def lanterns(im, t, art):
    lay = LAYOUT[art]
    n = 0
    for s in lay['strings']:
        wy = string_points(s)
        for x in range(-1, N + 1):
            put(im, x, wy(x + .5), col('#2A1A22'))
        for x in s['xs']:
            kind = 'red' if n % 2 == 0 else 'white'
            im = lantern(im, x, wy(x) + 1, kind, swing_at(t, n))
            n += 1
    if lay['sidestrings']:
        # on the face, two short strings climb from the eaves into the top corners, in the side columns only
        for side in (0, 1):
            pts = [(1.0, 1.0), (9.0, 28.0)] if side == 0 else [(62.0, 1.0), (54.0, 28.0)]
            (xa, ya), (xb, yb) = pts
            for y in range(int(ya), int(yb) + 1):
                u = (y - ya) / (yb - ya)
                put(im, xa + (xb - xa) * u + 1.4 * math.sin(math.pi * u) * (1 if side == 0 else -1), y,
                    col('#2A1A22'))
            for j, u in enumerate((.22, .58)):
                y = ya + (yb - ya) * u
                x = xa + (xb - xa) * u + 1.4 * math.sin(math.pi * u) * (1 if side == 0 else -1)
                kind = 'white' if (j + side) % 2 else 'red'
                im = lantern(im, round(x) - (1 if side == 0 else 0), round(y), kind,
                             swing_at(t, n) * (1 if side == 0 else -1) if j == 0 else 0)
                n += 1
    return im


# ---- the great drum

DRUM_SKIN = col('#DCC49A')
DRUM_SKIN_LIT = col('#FFF4DC')


def drum_geom(art):
    d = LAYOUT[art]['drum']
    return d['cx'], d['cy'], d['a'], d['b'], d['far'], d['rise']


@functools.lru_cache(maxsize=None)
def barrel(art):
    """The barrel's outline, from the near skin to the far end, bulging in the middle."""
    cx, cy, a, b, far, rise = drum_geom(art)
    m = np.zeros((N, N), bool)
    for u in np.linspace(0, 1, 40):
        bulge = 1 + .17 * math.sin(math.pi * u)
        k = 1 - .1 * u
        m |= ell(cx + far * u, cy + rise * u, a * bulge * k, b * bulge * k)
    return m


def strike_point(art, depth):
    """Where the sticks meet the skin, a little above the middle on the drummer's side, lower as he bends."""
    cx, cy, a, b, far, rise = drum_geom(art)
    return cx - .4 * a, cy - .12 * b + .42 * b * depth


def ring_at(t, art):
    """The ring of light on the skin: (centre, radius in skin widths, strength) or None."""
    for h in sorted(HITS, reverse=True):
        s = t - h
        if 0 <= s <= 3:
            return strike_point(art, DEPTH[h]), .12 + .4 * s, (1 - s / 4.4) * .75
    return None


def great_drum(im, t, art):
    cx, cy, a, b, far, rise = drum_geom(art)
    d = LAYOUT[art]['drum']
    stand = d['stand']
    # the stand: upright legs and level rails, a cradle under the barrel, all timber
    bottom = cy + b * 1.02
    wood, wood_lit, wood_dk = col('#4A2C1E'), col('#9A6A42'), col('#2A1812')
    for lx in (cx - a * .55, cx + a * .55, cx + far - a * .4, cx + far + a * .55):
        leg = (np.abs(CX - lx) <= .8) & (CY > bottom - 2.5) & (CY <= stand)
        im = over(im, leg, wood)
        im = over(im, leg & (CX < lx), wood_lit)
    for ry in (stand - 2.2,):
        rail = (CX > cx - a * .55 - 1) & (CX <= cx + far + a * .55 + 1) & (np.abs(CY - ry) <= .6)
        im = over(im, rail, wood)
        im = over(im, rail & tops(rail), wood_lit)
    cradle = (CX > cx - a * .9) & (CX <= cx + far + a * .8) & (CY > bottom - 1.6) & (CY <= bottom + .6)
    im = over(im, cradle & ~barrel(art), wood_dk)
    im = over(im, cradle & ~barrel(art) & tops(cradle | barrel(art)), wood)
    # the barrel: lacquered red-brown, lit along its top by the lanterns, dark beneath, with two iron bands
    bm = barrel(art)
    v = np.clip((CY - (cy - b)) / (2 * b), 0, 1)[..., None]
    body = col('#D0683A') * (1 - v) + col('#5A1C16') * v
    im = np.where(bm[..., None], body, im)
    hi = bm & (np.abs((CY - (cy - b * .62 + rise * (CX - cx) / far))) <= .7)
    im = over(im, hi, col('#F09A5A'), .75)
    im = over(im, tops(bm), col('#E8A070'), .8)
    # the stave lines, faint, along the barrel
    for f in (-.3, .25):
        ln = bm & (np.abs(CY - (cy + b * f + rise * (CX - cx) / far)) <= .4) & (CX > cx + a * .3)
        im = over(im, ln, col('#3A1010'), .25)
    # the near skin's edge: a dark rim and a ring of iron studs round it
    skin = ell(cx, cy, a, b)
    rim = ell(cx + .9, cy, a + 1.3, b + .9) & ~skin & bm
    im = over(im, rim, col('#3A1414'))
    ang = np.linspace(0, 2 * math.pi, 18, endpoint=False) + .17
    for th in ang:
        sx, sy = cx + 1.6 + (a + .9) * math.cos(th), cy + (b + .4) * math.sin(th)
        if math.cos(th) > .3:
            put(im, sx, sy, col('#E0B070'))
    # the far end's band of studs, where it shows
    for th in ang:
        sx, sy = cx + far - 1.2 + (a * .9 * .95) * math.cos(th), cy + rise + (b * .9 * .95) * math.sin(th)
        if math.cos(th) > .55:
            put(im, sx, sy, col('#A0683A'))
    # the skin: pale hide, lit from above, a soft shade at its far edge and foot
    r = np.sqrt(((CX - cx) / a) ** 2 + ((CY - cy) / b) ** 2)
    sh = np.clip((CX - cx) / a * .5 + (CY - cy) / b * .5, -1, 1)
    sc = DRUM_SKIN[None, None, :] * (1 - .16 * np.clip(sh, 0, 1)[..., None]) * (1 - .1 * np.clip(r - .7, 0, 1)[..., None] / .3)
    im = np.where(skin[..., None], sc, im)
    soft = np.clip(1 - np.hypot((CX - cx + .3 * a) / a, (CY - cy + .35 * b) / b) / .9, 0, 1) * .45
    im = np.where(skin[..., None], im * (1 - soft[..., None]) + DRUM_SKIN_LIT * soft[..., None], im)
    im = over(im, skin & edge(skin, 0, -1), DRUM_SKIN_LIT, .6)
    # the ring of light after a stroke
    rg = ring_at(t, art)
    if rg:
        (px, py), rad, s = rg
        dd = np.sqrt(((CX - px) / a) ** 2 + ((CY - py) / b) ** 2)
        band = np.clip(1 - np.abs(dd - rad) / .3, 0, 1) * s
        im = np.where(skin[..., None], im * (1 - band[..., None]) + DRUM_SKIN_LIT * band[..., None], im)
    return im


# ---- the drummers

# A pose, seen from behind and a little to the side, facing right, at size 1, as points from the feet's middle:
# hip, the shoulders' middle, head, the front and back knees and feet, and for each arm (the far one, at the
# picture's right, and the near one) the elbow, the hand and the stick's tip. The shoulders stand SHW either side.
SHW = 2.5


def P(hip, sh, head, kf, kb, ff, fb, far, near):
    return dict(hip=hip, sh=sh, head=head, kf=kf, kb=kb, ff=ff, fb=fb, far=far, near=near)


def arm(e, h, v):
    """An arm's elbow and hand, and the stick's tip at v from the hand."""
    return (e, h, (h[0] + v[0], h[1] + v[1]))


LEGS = ((4.0, -4.4), (-2.8, -4.2), (5.0, 0), (-4.8, 0))
POSES = {
    # the top of the swing: leaning back like a drawn bow, both arms high, the sticks high and back, apart
    'high': P((.8, -8.6), (-.4, -14.6), (-.7, -17.9), *LEGS,
              arm((2.8, -18.4), (2.2, -22.6), (-1.5, -6.2)), arm((-3.8, -18.2), (-3.6, -22.4), (-1.5, -6.2))),
    # rising again, the sticks upright
    'up': P((.5, -8.4), (.3, -14.4), (.4, -17.7), *LEGS,
            arm((3.4, -18.2), (3.4, -22.2), (0, -6.0)), arm((-2.8, -18.2), (-2.2, -22.2), (0, -6.0))),
    # coming down: the arms forward over the head, the sticks reaching for the skin
    'wind': P((.3, -8.2), (.9, -14.2), (1.3, -17.4), *LEGS,
              arm((4.4, -17.4), (6.4, -20.0), (5.0, -2.2)), arm((-1.0, -17.6), (2.4, -20.6), (5.0, -2.2))),
}


def strike_pose(depth, reach):
    """The stroke: leaning in, the sticks on the skin at `reach` (x, y from the feet), the body lower by depth."""
    d = depth
    hip = (.2 - .3 * d, -7.8 + 1.8 * d)
    sh = (1.8 + .6 * d, -13.8 + 2.2 * d)
    head = (2.5 + .7 * d, -17.0 + 2.0 * d)
    tx, ty = reach
    far = ((sh[0] + SHW + 1.4, sh[1] + 1.6), (tx - 4.4, ty - .2), (tx, ty - 1.0))
    near = ((sh[0] - SHW + 2.2, sh[1] + 2.8), (tx - 4.6, ty + 1.8), (tx - .2, ty + 1.2))
    return P(hip, sh, head, (4.4 + .3 * d, -4.0 + .8 * d), (-3.0 - .4 * d, -3.8 + .6 * d), (5.2 + .3 * d, 0),
             (-5.0 - .4 * d, 0), far, near)


def drummer_pose(t):
    """The great drummer's pose at step t: (name, depth)."""
    t %= STEPS
    if t in HITS:
        return 'strike', DEPTH[t]
    for h in HITS:
        if t == h - 1 and h != 26:
            return 'wind', 0.0
        if t == h + 1:
            return 'up', 0.0
    return 'high', 0.0


SKINS = {'a': ('#C8865C', '#8A5638', '#E4A878'), 'b': ('#E0A880', '#A87050', '#F6C8A0'),
         'c': ('#9A5C3A', '#6A3824', '#BA7A50')}


def person(im, ox, oy, s, flip, pose, look):
    """A drummer seen from behind and a little to the side, the feet's middle at (ox, oy), size s, facing right
    (flip 1) or left (-1). look: colours (skin, coat, coat light, sash, hair)."""
    skin, skin_dk, skin_lt = (col(c) for c in SKINS[look['skin']])
    coat, coat_lt, sash = col(look['coat']), col(look['coat_lt']), col(look['sash'])
    hairc = col(look.get('hair', '#241A1E'))
    trou, trou_lt = col('#1C1828'), col('#3E3650')

    def p(q):
        return ox + flip * q[0] * s, oy + q[1] * s

    hip, sh, head = p(pose['hip']), p(pose['sh']), p(pose['head'])
    kf, kb, ff, fb = p(pose['kf']), p(pose['kb']), p(pose['ff']), p(pose['fb'])
    (fe, fh, ft), (ne, nh, nt) = [[p(q) for q in a] for a in (pose['far'], pose['near'])]
    shf = (sh[0] + flip * SHW * s, sh[1] + .2 * s)
    shn = (sh[0] - flip * SHW * s, sh[1] - .2 * s)
    w = max(1.3, 1.75 * s)
    sw = max(1.35, 1.45 * s)
    stick, stick_dk = col(look.get('stick', '#F4E2B4')), col(look.get('stick_dk', '#C8A470'))
    # the far arm and its stick, behind the body
    a_far = seg(*shf, *fe, w) | seg(*fe, *fh, w * .92)
    im = over(im, seg(*fh, *ft, sw), stick_dk)
    im = over(im, a_far, skin_dk)
    im = over(im, disc(*fh, .75 * s), skin_dk)
    # the legs: dark trousers, white tabi
    legs = seg(*hip, *kb, 2.3 * s) | seg(*kb, *fb, 2.0 * s) | seg(*hip, *kf, 2.3 * s) | seg(*kf, *ff, 2.0 * s)
    im = over(im, legs, trou)
    im = over(im, legs & (edge(legs, -flip, 0) | tops(legs)), trou_lt)
    for f in (ff, fb):
        feet = (np.abs(CY - (f[1] - .5)) <= .5) & (np.abs(CX - (f[0] + flip * .5 * s)) <= 1.2 * s)
        im = over(im, feet, col('#F2EEE4'))
    # the coat from behind: sleeveless, the shoulders to below the hip, a white collar at the neck, a sash
    hem_l = (hip[0] - 2.2 * s, hip[1] + 1.8 * s)
    hem_r = (hip[0] + 2.2 * s, hip[1] + 1.8 * s)
    left, right = (shn, shf) if flip == 1 else (shf, shn)
    torso = poly([(left[0] - .3 * s, left[1]), (right[0] + .3 * s, right[1]), hem_r, hem_l])
    im = over(im, torso, coat)
    im = over(im, torso & (tops(torso) | edge(torso, -flip, 0)), coat_lt)
    im = over(im, torso & (np.abs(CY - (hip[1] - .1 * s)) <= .75 * s), sash)
    # the neck and the head: the nape, dark hair, an ear on the side he faces, the twisted headband and its knot
    im = over(im, seg(*sh, *head, 1.6 * s), skin_dk)
    collar = torso & (np.hypot(CX - sh[0], (CY - sh[1]) * 1.6) <= 1.6 * s + .6) & (CY <= sh[1] + .9 * s)
    if s > .8:
        im = over(im, collar, col('#F4F0E6'))
    r = 2.3 * s
    hd = disc(*head, r)
    im = over(im, hd, hairc)
    im = over(im, hd & tops(hd), hairc * 1.8 + .05)
    im = over(im, hd & (CY > head[1] + .25 * r) & ((CX - head[0]) * flip > .55 * r), skin)       # the ear
    im = over(im, hd & (CY > head[1] + .6 * r) & (np.abs(CX - head[0]) < .5 * r), skin_dk)      # the nape
    band = hd & (np.abs(CY - (math.floor(head[1] - .3 * r) + .5)) < .5)
    im = over(im, band, col('#ECE6DC'))
    kx, ky = head[0] - flip * .5 * r, math.floor(head[1] - .3 * r) + .5
    im = over(im, seg(kx, ky, kx - flip * 1.6 * s, ky + 1.4 * s, 1.0), col('#ECE8E0'))
    # the near arm and its stick, in front of the body
    a_near = seg(*shn, *ne, w) | seg(*ne, *nh, w * .92)
    im = over(im, a_near, skin)
    im = over(im, a_near & tops(a_near), skin_lt)
    im = over(im, a_far & tops(a_far) & ~a_near & ~hd, skin)
    sm = seg(*nh, *nt, sw)
    im = over(im, sm, stick)
    im = over(im, disc(*nh, .75 * s), skin)
    return im


MAIN_LOOK = dict(skin='a', coat='#24357A', coat_lt='#4A64B4', sash='#D49A34')
SIDE_LOOKS = [dict(skin='b', coat='#8A2634', coat_lt='#C04E54', sash='#E8C070', hair='#3A2418', stick='#FFF0C8',
                   stick_dk='#E0C890'),
              dict(skin='c', coat='#2A6A5E', coat_lt='#4E9A86', sash='#E8C070', stick='#FFF0C8', stick_dk='#E0C890')]


def great_drummer(im, t, art):
    d = LAYOUT[art]['drummer']
    name, depth = drummer_pose(t)
    if name == 'strike':
        px, py = strike_point(art, depth)
        reach = ((px - d['x']) / d['s'], (py - d['y']) / d['s'])
        pose = strike_pose(depth, reach)
    else:
        pose = POSES[name]
    return person(im, d['x'], d['y'], d['s'], 1, pose, MAIN_LOOK)


def side_drum(im, x, y, flip, s):
    """A smaller drum on a slanted stand, its skin turned to its player: a pale oval, a red-brown barrel away
    from the player, two stand legs."""
    a, b, far = 2.0 * s / .7, 3.2 * s / .7, -flip * 3.6 * s / .7
    m = np.zeros((N, N), bool)
    for u in np.linspace(0, 1, 16):
        m |= ell(x + far * u, y + .6 * u, a * (1 + .12 * math.sin(math.pi * u)), b * (1 + .12 * math.sin(math.pi * u)))
    for lx in (x + .3 * far, x + .9 * far):
        leg = seg(lx, y + b * .8, lx - flip * 1.4, y + b + 4.5 * s / .7, 1.2)
        im = over(im, leg, col('#3A2218'))
    v = np.clip((CY - (y - b)) / (2 * b), 0, 1)[..., None]
    im = np.where(m[..., None], col('#C0603A') * (1 - v) + col('#4A1814') * v, im)
    im = over(im, tops(m), col('#E8A070'), .7)
    sk_ = ell(x, y, a, b)
    im = over(im, ell(x - flip * .2, y, a + .8, b + .6) & ~sk_ & m, col('#3A1414'))
    im = over(im, sk_, col('#D6BC92'))
    im = over(im, sk_ & tops(sk_), col('#F0DCB4'))
    return im


SIDE_HIGH = POSES['high']


def side_pose(reach):
    """A side drummer's stroke: upright, both arms straight out at the shoulders, the sticks level on the skin."""
    tx, ty = reach
    sh = (1.0, -14.0)
    far = ((sh[0] + SHW + 1.0, sh[1] + 1.8), (tx - 3.0, ty - .9), (tx - .2, ty - 1.3))
    near = ((sh[0] - SHW + 2.0, sh[1] + 2.6), (tx - 3.2, ty + 1.1), (tx - .2, ty + .9))
    return P((.3, -8.2), sh, (.7, -17.4), *LEGS, far, near)


def side_hit(t, i):
    """The side drummers answer each stroke, one a step after it and the other a step after that."""
    for h in HITS:
        if t == h + 1 + i:
            return True
    return False


def side_players(im, t, art):
    for i, sp in enumerate(LAYOUT[art]['sides']):
        dx, dy = sp['drum']
        im = side_drum(im, dx, dy, sp['dir'], sp['s'])
        if side_hit(t, i):
            tx, ty = dx - sp['dir'] * 2.0 * sp['s'] / .7 * .2, dy - 1.0
            pose = side_pose(((tx - sp['x']) * sp['dir'] / sp['s'], (ty - sp['y']) / sp['s']))
        else:
            pose = SIDE_HIGH
        im = person(im, sp['x'], sp['y'], sp['s'], sp['dir'], pose, SIDE_LOOKS[i])
    return im


# ---- the crowd, and the child on someone's shoulders

HAIR = ['#2A1C18', '#4A2C1C', '#18121A', '#3A2E34', '#3A2418']
TOPS = ['#4A5A8A', '#8A4A52', '#5A7A5A', '#7A6A9A', '#9A7A4A']


def crowd(im, t, art):
    """Heads and shoulders from behind along the stage's front: round heads of dark hair, each crown lit warm by
    the lanterns, sloping shoulders in muted colours, the stage's edge showing between them."""
    y0 = LAYOUT[art]['crowd']
    for i, x in enumerate((2.5, 9.0, 15.5, 22.0, 28.5, 35.0, 54.5, 61.0)):
        y = y0 + 1.4 + (i % 2) * .8
        hair = col(HAIR[i % len(HAIR)])
        top = col(TOPS[i % len(TOPS)]) * .42
        body = ell(x, y + 5.2, 3.9, 3.4)
        im = over(im, body, top)
        im = over(im, body & edge(body, 0, -1) & (np.abs(CX - x) > 1.5), top * 1.35)
        head = disc(x, y, 2.0)
        im = over(im, head, hair)
        im = over(im, head & tops(head), hair * .5 + col('#B87A5A') * .5)
        im = over(im, head & (edge(head, -1, 0) | edge(head, 1, 0)) & (CY < y), hair * .6 + col('#C88660') * .3)
    return im


def child(im, t, art):
    """An adult from behind with a small child on the shoulders, holding her shins. The child wears a pale blue
    summer yukata with a dark sash and her hair tied up, holds a little drum out in one hand and its stick in the
    other, and the stick comes down a beat after the great drum."""
    x, y = LAYOUT[art]['child']          # the adult's head
    yuk, yuk_dk, yuk_lt = col('#A8C8EA'), col('#6A88B0'), col('#D4E8F8')
    adult = ell(x, y + 4.6, 5.0, 3.6)
    im = over(im, adult, col('#2E3A2C'))
    im = over(im, tops(adult), col('#56684A'))
    head = disc(x, y, 2.1)
    im = over(im, head, col('#2A1C18'))
    # the child's shins hang down either side of the adult's head, the adult's hands round them
    for sx in (-1, 1):
        shin = seg(x + sx * 2.6, y - 2.4, x + sx * 2.9, y + 1.0, 1.5)
        im = over(im, shin, yuk_dk)
        put(im, x + sx * 2.9, y + 1.6, col('#E8B890'))
        im = over(im, seg(x + sx * 4.2, y + 4.0, x + sx * 3.2, y + .2, 1.4), col('#2E3A2C'))     # the sleeve
        put(im, x + sx * 3.1, y - .2, col('#C08A68'))                                           # the hand
    im = over(im, tops(head), col('#6A4A40'))
    # her lap across the adult's head, her body, her head of tied-up hair
    lap = (np.abs(CX - x) <= 3.1) & (CY > y - 3.6) & (CY <= y - 1.8)
    im = over(im, lap, yuk_dk)
    torso = poly([(x - 1.7, y - 2.6), (x + 1.7, y - 2.6), (x + 1.3, y - 6.8), (x - 1.3, y - 6.8)])
    im = over(im, torso, yuk)
    im = over(im, torso & edge(torso, 1, 0), yuk_dk)
    im = over(im, torso & tops(torso), yuk_lt)
    im = over(im, torso & (np.abs(CY - (math.floor(y - 3.6) + .5)) < .5), col('#2A2A50'))
    hy = y - 8.6
    hd = disc(x, hy, 1.7)
    im = over(im, hd, col('#241A1E'))
    im = over(im, tops(hd), col('#6A4A44'))
    put(im, x, hy - 2.1, col('#241A1E'))                                  # the knot of tied-up hair
    # the little drum held out on the left, and the stick in the right hand
    late = t in CHILD_HITS
    dx, dy = x - 4.4, y - 6.6
    im = over(im, seg(x - 1.2, y - 6.2, dx + 1.2, dy + .4, 1.2), yuk)
    drum = ell(dx, dy, 1.6, 1.6)
    im = over(im, drum, col('#C8503A'))
    im = over(im, ell(dx + .6, dy, .9, 1.4), col('#F2E2C0'))
    if late:
        hx_, hy_, tip = x - .4, y - 6.4, (dx + 1.6, dy - .6)
    else:
        hx_, hy_, tip = x + 3.0, y - 8.6, (x + 2.6, y - 11.6)
    im = over(im, seg(x + 1.2, y - 6.2, hx_, hy_, 1.2), yuk)
    im = over(im, seg(hx_, hy_, *tip, 1.0), col('#F0D090'))
    put(im, hx_, hy_, col('#E8B890'))
    return im


# ---- a frame

def frame(k, art):
    t = tau(k)
    im = sky(art)
    im = roofline(im, art)
    im = gate(im, art)
    im = lanterns(im, t, art)
    im = courtyard(im, art)
    im = side_players(im, t, art)
    im = great_drum(im, t, art)
    im = great_drummer(im, t, art)
    im = crowd(im, t, art)
    im = child(im, t, art)
    out = {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}
    if not art:                                                # nothing beside the clock may change
        still = sky(False)
        for y in range(28):
            for x in range(10, 55):
                out[(x, y)] = hx(still[y, x])
    return out


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


MOMENTS = (0, 6, 8, 18, 24, 27, 36, 39)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the dusk': SKY})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
