"""Chess in the Park: players hunch over a stone chess table under plane trees; a clock is tapped, a knight jumps, onlookers lean in.
Games IV: Game Night, 2027-09-06 18:00.

The picture: a square stone table on one central post with an inlaid board of green slate and pale stone, two round stone
stools set symmetrically at its sides, on packed sand under the plane trees' shade, the low sun from the left coming through a
gap in the leaves onto the table and breaking into leaf shadows round it; the mottled foot of a plane trunk at the face's
left edge. On the left, White: an older man with close grey hair and deep brown skin in a pale blue windbreaker. On the right,
Black: a young woman with black hair in a low bun, in a mustard jumper. Behind each player's back stands a whole onlooker, feet
on the sand, bent forward with the hands behind the back, in the face's side columns at the players' scale: a boy of about
fourteen in a rust hoodie and jeans, a grey-haired woman in a lilac cardigan and grey trousers. At 1x the waiting hands rest
on the table beside the board, so it reads as a checkerboard in every frame; the table's near rim is lit over a shaded front,
the post is dark, and each stool is a lit cap on a shaded drum.

The board is right: 8 x 8, a1 dark, so the near corner square at each player's right is light (FIDE Laws of Chess, 2.1). White
sits on the left, so the ranks run left to right and file h is nearest us. The position is the Two Knights Defence after
1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6, every piece on its square; pieces are Staunton shapes in profile, kings without their cross (at
3 px it makes a plus sign). In the art each piece keeps a row of board clear behind it: rook notched, knight a horse's head,
bishop a slit mitre, queen a small crown, king a row taller with a flat top, pawns short and round. The clock is a light beech
case with a plain button over each side and its two displays left blank (two dials side by side read as eyes; FIDE Laws 6.1:
two displays, only one running); the side whose button is down has stopped.

Scale, two cameras, both level and without perspective: the face looks down 30 degrees at 36.4 px a metre (a square 2 x 1 px,
people's heads 8 px, the table 28 px across); the art comes 3 times closer, looking down 56 degrees at 109 px a metre (a
square 6 x 5 px, the knight 4 x 4 px), where only the players' forearms and hands reach in. Board 44 cm, table 77 cm, its top
75 cm up, stools 30 cm across.

The story, a blitz exchange on a shared beat of three frames, Black a frame behind White: 4.Ng5 (the knight lifted, jumped two
ranks to f5, set down on g5), White taps the clock; 4...Na5 (two files to a6, down to a5), Black taps; 5.Nf3 and 5...Nc6 jump
back the same way, so the loop closes on the position it began with, as a repetition. The woman behind Black leans in from the
first jump to the last. Frame 0 shows White's knight in the air at the corner of its L.

Helpers: Tones, colours, whole, vn (as in field_trip.py); a small ray caster (hit_box, hit_disc, trace, canopy, scene) for the
table, stools, trunk and the turned clock with its leaf shadows; poly, limb, elbow, HEADS and PEOPLE for the figures;
ART_PIECES, FACE_PIECES, MOVES, position, hands and art_arm for the game.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'park-chess'
FRAMES, SPEED = 48, 200
META = {"title": "Chess in the Park", "category": "creative",
        "description": "Blitz at a stone chess table under the plane trees: a knight jumps, the clock is tapped, and the "
                       "onlookers lean in. #chess #park #pixelart"}
TEXT = ('#FFF6E2', '#F4D98C')

pk.register_ramps({
    # the table, its post and the stools: pale stone, green-grey in shade, cream in the low sun
    'gn_park_stone': pk.make_ramp(['#1E2C30', '#3E4E4C', '#6C766C', '#9C9E8C', '#C8C2A8', '#EEE4C8']),
    # the board's dark squares: green slate
    'gn_park_slate': pk.make_ramp(['#0A1618', '#16282A', '#24403A', '#36584A', '#527460', '#7C9A80']),
    # the ground: packed sand and gravel, deep green-grey under the leaves, warm sand in the sun
    'gn_park_gravel': pk.make_ramp(['#121C1C', '#22302C', '#3A4838', '#5E6648', '#8E8A62', '#C2B488']),
    # the pieces
    'gn_park_ivory': pk.make_ramp(['#4A3A34', '#78624E', '#A48A6C', '#CCB28E', '#EAD8B6', '#FFF8E4']),
    'gn_park_ebony': pk.make_ramp(['#08060A', '#161016', '#261C24', '#3A2E36', '#5A4A50', '#8A7678']),
    # the clock's beech case
    'gn_park_wood': pk.make_ramp(['#1A0C0A', '#381C12', '#5A3018', '#824A22', '#AA6C34', '#D4985A']),
    # a plane tree's bark: olive and grey plates peeling to cream
    'gn_park_bark': pk.make_ramp(['#1E2620', '#3C4832', '#66704C', '#94966E', '#C4C096', '#EAE4C2']),
    # fallen plane leaves
    'gn_park_leaf': pk.make_ramp(['#2A1A10', '#523018', '#80501E', '#AC7A2C', '#D0A648', '#F0D488']),
    # people: three skins, hair, and plain clothes in colours apart from the leaves and the stone
    'gn_park_skin_deep': pk.make_ramp(['#1A0C0A', '#36180F', '#55291A', '#764028', '#985A3A', '#BC7E58']),
    'gn_park_skin_mid': pk.make_ramp(['#2A140E', '#57301E', '#87522F', '#B07446', '#D09A66', '#EEC294']),
    'gn_park_skin_light': pk.make_ramp(['#3A201A', '#7A4A38', '#B27A5E', '#D8A27E', '#F0C6A2', '#FFE6CE']),
    'gn_park_hair': pk.make_ramp(['#0C0808', '#1E1414', '#36242A', '#56383A', '#7E5A52', '#A88478']),
    'gn_park_grey': pk.make_ramp(['#2C2C34', '#4E5058', '#787A80', '#A2A4A6', '#C8C8C4', '#EEEEE6']),
    'gn_park_navy': pk.make_ramp(['#121C30', '#22365A', '#365886', '#5480B0', '#80A8D0', '#BCD4EC']),
    'gn_park_mustard': pk.make_ramp(['#3A2010', '#6E4414', '#A26E1A', '#CC9624', '#E8BC44', '#FCE08A']),
    'gn_park_lilac': pk.make_ramp(['#24183A', '#40305E', '#614C86', '#8670AA', '#AC98C8', '#D4C6E4']),
    'gn_park_rust': pk.make_ramp(['#2A0C0C', '#521814', '#80281C', '#A83E26', '#CC623C', '#EC9466']),
    'gn_park_denim': pk.make_ramp(['#101626', '#1C2840', '#2C3E5C', '#42587A', '#62789A', '#8EA0BA']),
})
SKIN_D, SKIN_M, SKIN_L, HAIR, GREY, NAVY, MUSTARD, LILAC, RUST, DENIM = (
    'gn_park_' + w for w in ('skin_deep', 'skin_mid', 'skin_light', 'hair', 'grey', 'navy', 'mustard', 'lilac', 'rust', 'denim'))
STONE, SLATE, GRAVEL, IVORY, EBONY, WOOD, BARK, LEAF = (
    'gn_park_' + w for w in ('stone', 'slate', 'gravel', 'ivory', 'ebony', 'wood', 'bark', 'leaf'))
FINE = (STONE, GRAVEL, BARK)            # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel, so that light is laid along each material's own ramp. -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        y0 = foot - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the camera: level, no perspective, pitched down. The face looks down 30 degrees, so a square of the board is 2 x 1 px; the
# art comes three times as close and looks down more steeply (56.4 degrees), so a square is 6 x 5 px and the pieces
# stand clear of the ones behind them. A metre across is s columns.

SQ = 0.055                              # a square of the board, in metres (a park table's inlaid board of 44 cm)
SUN = np.array([-0.70, 0.58, -0.30])
SUN = SUN / np.linalg.norm(SUN)
TOP = 0.75                              # the table's top, in metres above the ground
HALF = 0.385                            # half the table's width
BOARD = 4 * SQ                          # half the board's width
VIEW = {False: dict(s=2.0 / SQ, pitch=math.degrees(math.asin(0.5)), far=35),
        True: dict(s=6.0 / SQ, pitch=math.degrees(math.asin(5 / 6)), far=23)}
for _v in VIEW.values():
    _c, _s = math.cos(math.radians(_v['pitch'])), math.sin(math.radians(_v['pitch']))
    _v.update(cos=_c, sin=_s, fwd=np.array([0.0, -_s, _c]), upv=np.array([0.0, _c, _s]))
    _v['gy'] = _v['far'] + _v['s'] * (_c * TOP + _s * BOARD)       # the row of the ground under the table's middle


def to_panel(art, x, y, z):
    v = VIEW[art]
    return 32 + x * v['s'], v['gy'] - v['s'] * (v['cos'] * y + v['sin'] * z)


# solids: boxes (x0, x1, y0, y1, z0, z1, material) and upright round slabs (x, z, r, y0, y1, material)
BOXES = [(-HALF, HALF, TOP - 0.07, TOP, -HALF, HALF, 'top'),     # the top, with the board inlaid flush
         (-0.14, 0.14, 0.06, TOP - 0.07, -0.14, 0.14, 'post'),
         (-0.21, 0.21, 0.0, 0.06, -0.21, 0.21, 'post'),
         ]
DISCS = [(-0.58, 0.0, 0.15, 0.0, 0.45, 'seat'), (0.58, 0.0, 0.15, 0.0, 0.45, 'seat')]       # round stone stools
# the chess clock: a light beech case on the table's far side, turned a little toward White, its front plain and a button on top
# of each side (White's on the left); the side whose button is down has stopped and the other runs
CLOCK = dict(c=np.array([0.0, TOP, 0.302]), w=0.22, d=0.08, h=0.11, yaw=math.radians(-24))     # clear of the board, on the top
BUTTONS = {'w': -0.062, 'b': 0.062}


def clock_frame():
    c, sn = math.cos(CLOCK['yaw']), math.sin(CLOCK['yaw'])
    return np.array([[c, 0, sn], [0, 1, 0], [-sn, 0, c]])         # local to world


def clock_point(x, y, z):
    return CLOCK['c'] + clock_frame() @ np.array([x, y, z])


TRUNKS = {False: (-0.95, 2.3, 0.2), True: (-0.55, 2.2, 0.26)}       # a plane tree behind the table: x, z, radius


def hit_box(o, d, b):
    x0, x1, y0, y1, z0, z1 = b[:6]
    lo = np.array([x0, y0, z0])
    hi = np.array([x1, y1, z1])
    with np.errstate(divide='ignore', invalid='ignore'):
        t0 = (lo - o) / d
        t1 = (hi - o) / d
    tmin = np.nanmax(np.minimum(t0, t1), axis=-1)
    tmax = np.nanmin(np.maximum(t0, t1), axis=-1)
    ok = (tmax >= tmin) & (tmax > 1e-6)
    t = np.where(ok, np.maximum(tmin, 1e-6), np.inf)
    p = o + d * t[..., None]
    n = np.zeros_like(p)
    for a, (l, h) in enumerate(zip(lo, hi)):
        n[..., a] = np.where(np.abs(p[..., a] - l) < 1e-5, -1.0, np.where(np.abs(p[..., a] - h) < 1e-5, 1.0, 0.0))
    return t, n


def hit_disc(o, d, c):
    cx, cz, r, y0, y1 = c[:5]
    ox, oz = o[..., 0] - cx, o[..., 2] - cz
    dx, dz = d[..., 0], d[..., 2]
    a = dx * dx + dz * dz
    b = 2 * (ox * dx + oz * dz)
    cc = ox * ox + oz * oz - r * r
    disc = b * b - 4 * a * cc
    with np.errstate(invalid='ignore', divide='ignore'):
        ts = (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a)
    y = o[..., 1] + d[..., 1] * ts
    side = (disc >= 0) & (y >= y0) & (y <= y1) & (ts > 1e-6)
    with np.errstate(invalid='ignore', divide='ignore'):
        tt = (y1 - o[..., 1]) / d[..., 1]
    px, pz = ox + dx * tt, oz + dz * tt
    cap = (px * px + pz * pz <= r * r) & (tt > 1e-6)
    t = np.where(cap, tt, np.where(side, ts, np.inf))
    p = o + d * t[..., None]
    n = np.zeros_like(p)
    n[..., 1] = np.where(cap, 1.0, 0.0)
    rad = np.stack([p[..., 0] - cx, np.zeros_like(t), p[..., 2] - cz], -1) / r
    n = np.where((cap)[..., None], n, rad)
    return t, n


def trace(o, d, art, solids=True, down='b'):
    """The nearest thing each ray meets: (t, normal, material index). Materials: 0 ground, 1 top, 2 post, 3 seat, 4 clock, 5 trunk,
    6 a clock button."""
    names = ['ground', 'top', 'post', 'seat', 'clock', 'trunk']
    with np.errstate(divide='ignore', invalid='ignore'):
        tg = np.where(d[..., 1] < 0, -o[..., 1] / d[..., 1], np.inf)
    best = tg
    nrm = np.zeros(o.shape)
    nrm[..., 1] = 1.0
    mat = np.zeros(o.shape[:-1], int)
    cands = []
    if solids:
        cands += [(hit_box(o, d, b), names.index(b[6])) for b in BOXES]
        cands += [(hit_disc(o, d, c), names.index(c[5])) for c in DISCS]
    tx, tz, tr = TRUNKS[art]
    cands.append((hit_disc(o, d, (tx, tz, tr, 0.0, 9.0)), 5))
    if solids:
        R = clock_frame()
        ol, dl = (o - CLOCK['c']) @ R, d @ R            # into the clock's own frame
        w, dd, h = CLOCK['w'] / 2, CLOCK['d'] / 2, CLOCK['h']
        t, n = hit_box(ol, dl, (-w, w, 0.0, h, -dd, dd))
        cands.append(((t, n @ R.T), 4))
        for side, bx in BUTTONS.items():
            top = h + (0.006 if side == down else 0.026)
            t, n = hit_box(ol, dl, (bx - 0.016, bx + 0.016, h - 0.01, top, -0.018, 0.018))
            cands.append(((t, n @ R.T), 6))
    for (t, n), m in cands:
        better = t < best
        best = np.where(better, t, best)
        nrm = np.where(better[..., None], n, nrm)
        mat = np.where(better, m, mat)
    return best, nrm, mat


def canopy(p):
    """How much sun gets through the plane trees' leaves to a point, 0..1: their shadow cast along the sun's rays from 7 m up."""
    k = (7.0 - p[..., 1]) / SUN[1]
    qx, qz = p[..., 0] + SUN[0] * k, p[..., 2] + SUN[2] * k
    a = vn(qx, qz, 0.30, 11) * 0.5 + vn(qx, qz, 0.11, 4) * 0.5
    # a broad gap in the leaves lets the sun onto the table and the near ground; the ground behind lies in shade
    cx, cz = 0.0 + SUN[0] * (7.0 - TOP) / SUN[1], 0.0 + SUN[2] * (7.0 - TOP) / SUN[1]
    gap = np.exp(-(((qx - cx) / 0.42) ** 2 + ((qz - cz) / 0.36) ** 2))
    v = a + 0.6 * gap - 0.35 * np.clip(p[..., 2] - 1.0, 0, 2)
    return np.clip((v - 0.56) / 0.07, 0, 1)


SCENES = {}


def scene(art, down='b'):
    """The still parts of a version as Tones: ground, tree, table, post, stools and clock, cast with 4 x 4 rays a pixel, and a
    mask of where the board is (for the pieces), by file and rank."""
    v = VIEW[art]
    s, gy = v['s'], v['gy']
    ss = 4
    off = (np.arange(ss) + 0.5) / ss
    px = (XX[..., None, None] + off[None, None, :, None])
    py = (YY[..., None, None] + off[None, None, None, :])
    px, py = np.broadcast_arrays(px, py)
    X = (px - 32) / s
    U = (gy - py) / s
    o = X[..., None] * np.array([1.0, 0, 0]) + U[..., None] * v['upv'] - 20 * v['fwd']
    d = np.broadcast_to(v['fwd'], o.shape)
    t, n, m = trace(o, d, art, down=down)
    p = o + d * t[..., None]
    # sun: Lambert on the side facing it, no light in a cast shadow, leaves overhead
    lam = np.clip((n * SUN).sum(-1), 0, 1)
    ts, _, _ = trace(p + n * 1e-4, np.broadcast_to(SUN, p.shape), art, down=down)
    lit = lam * (ts == np.inf) * canopy(p)
    # each material's step: a shade tone, plus what the sun adds
    base = np.choose(m, [4.4, 4.8, 2.8, 3.0, 3.8, 2.6, 3.4])
    gain = np.choose(m, [4.0, 4.4, 5.4, 5.6, 4.6, 4.6, 4.6])
    grain = np.choose(m, [vn(p[..., 0] * 40, p[..., 2] * 40, 1.0, 2), vn(p[..., 0] * 30, p[..., 2] * 30, 1.0, 5),
                          vn(p[..., 0] * 30, p[..., 1] * 30, 1.0, 6), vn(p[..., 0] * 30, p[..., 2] * 30, 1.0, 7),
                          np.full(t.shape, 0.5), np.zeros_like(t), np.full(t.shape, 0.5)])
    step = base + gain * lit + 0.7 * (grain - 0.5)
    # shapes that read at 1x: the top's near rim lit, its front face in shade, the post dark, each stool a lit cap on a shaded drum
    up, front_n, west = n[..., 1] > 0.5, n[..., 2] < -0.5, n[..., 0] < -0.3
    step = np.where((m == 1) & up & (p[..., 2] < -HALF + 0.03), step + 1.8, step)
    step = np.where((m == 1) & front_n, 2.6 + 1.6 * lit, step)
    step = np.where(m == 2, 1.4 + np.where(west, 1.2, 0.0) + 2.0 * lit, step)
    step = np.where((m == 3) & up, 6.0 + 2.6 * lit, np.where(m == 3, 2.2 + 3.4 * lit, step))
    # the clock: a light beech case, its lit top palest, the front a step down, the side turned from the sun darker
    step = np.where((m == 4) & up, 8.2 + 1.0 * lit, np.where(m == 4, np.where(west, 7.0, 5.6) + 1.2 * lit, step))
    # the board: inlaid squares on the top, flush; a1 dark, so each player's near right corner is light
    top = (m == 1) & (n[..., 1] > 0.5)
    inb = top & (np.abs(p[..., 0]) < BOARD) & (np.abs(p[..., 2]) < BOARD)
    rank = np.clip(np.floor((p[..., 0] + BOARD) / SQ), 0, 7).astype(int)          # 0 = rank 1, at White's side (left)
    fil = np.clip(np.floor((BOARD - p[..., 2]) / SQ), 0, 7).astype(int)          # 0 = file a, the far side
    light_sq = (rank + fil) % 2 == 1
    # the plane's bark: olive plates, grey and cream where it has peeled
    ang = np.arctan2(p[..., 2] - TRUNKS[art][1], p[..., 0] - TRUNKS[art][0])
    peel = vn(ang * 2.2, p[..., 1] * 2.6, 1.0, 9) * 0.7 + vn(ang * 5.0, p[..., 1] * 6.0, 1.0, 3) * 0.3
    # majority material per pixel, mean step within it
    names = [GRAVEL, STONE, STONE, STONE, WOOD, BARK, WOOD]   # the clock's mean step comes from its faces above
    key = np.where(inb, np.where(light_sq, 7, 6), np.where(m == 6, 8, m))
    T = Tones()
    flat = key.reshape(N, N, -1)
    stp = step.reshape(N, N, -1)
    counts = np.stack([(flat == q).sum(-1) for q in range(9)], -1)
    win = counts.argmax(-1)
    for q in range(9):
        on = win == q
        if not on.any():
            continue
        mean = (stp * (flat == q)).sum(-1) / np.maximum(1, (flat == q).sum(-1))
        if q == 6:
            T.put(on, SLATE, 1.2 + 0.42 * mean)
        elif q == 7:
            T.put(on, STONE, 0.6 + 0.62 * mean)
        elif q == 8:
            T.put(on, WOOD, 6.4)                       # plain button tops a little darker than the case: dark ones read as eyes
        elif q == 5:
            pl = (peel.reshape(N, N, -1) * (flat == q)).sum(-1) / np.maximum(1, (flat == q).sum(-1))
            T.put(on, BARK, mean + np.where(pl > 0.60, 2.6, np.where(pl < 0.38, -1.0, 0.6)))
        else:
            T.put(on, names[q], mean)
    SCENES[(art, down)] = T
    return T


# ---- the pieces, drawn standing in profile; White's face the right (toward Black), Black's the left. Letters: L lit, M mid, D dark

ART_PIECES = {
    # each piece fits its square with a row of board to spare behind it, so a rank reads as a row of separate pieces
    'P': ['.L.', 'LMD', 'MMD'],                       # short and round
    'R': ['L.M.D', 'LMMMD', 'LMMMD', 'LMMMD'],        # a squat tower, notched along its top
    'N': ['.LM.', 'LMMD', '.LMD', 'LMMD'],            # a horse's head, muzzle to the opponent
    'B': ['.L.', 'L.D', 'LMD', 'LMD'],                # a mitre with its slit
    'Q': ['L.M.D', '.LMD.', '.LMD.', 'LMMMD'],        # a small crown on a slim waist
    'K': ['.LMD.', 'LMMMD', 'LMMMD', '.LMD.', 'LMMMD'],   # a little taller, its top plain and flat
}
FACE_PIECES = {
    'P': ['L'], 'R': ['LM'], 'N': ['.L', 'LM'], 'B': ['L', 'M'], 'Q': ['L', 'M'], 'K': ['L', 'L', 'M'],
}
INK = {'w': dict(L=(IVORY, 9.6), M=(IVORY, 8.2), D=(IVORY, 4.4)),
       'b': dict(L=(EBONY, 6.0), M=(EBONY, 2.4), D=(EBONY, 0.6))}
# the position after 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 (the Two Knights Defence), White to move: square -> piece
START = {}
for _f, _p in zip('abcdefgh', 'RNBQK..R'):
    if _p != '.':
        START[_f + '1'] = 'w' + _p
for _f, _p in zip('abcdefgh', 'R.BQKB.R'):
    if _p != '.':
        START[_f + '8'] = 'b' + _p
for _f in 'abcdefgh':
    START[_f + ('4' if _f == 'e' else '2')] = 'wP'
    START[_f + ('5' if _f == 'e' else '7')] = 'bP'
START.update({'c4': 'wB', 'f3': 'wN', 'c6': 'bN', 'f6': 'bN'})


def square_xy(art, sq):
    """The panel column of a square's left edge and the row of its near edge."""
    f, r = 'abcdefgh'.index(sq[0]), int(sq[1]) - 1
    if art:
        return 8 + 6 * r, 23 + 5 * f + 3
    return 24 + 2 * r, 35 + f


def piece(T, art, who, x, foot):
    rows = (ART_PIECES if art else FACE_PIECES)[who[1]]
    # the king stands on its square's near row, so its extra height leaves the row of board behind it clear
    T.sprite(rows, x + (0 if (len(rows[0]) == 5 or not art) else 1), foot + (1 if art and who[1] == 'K' else 0), INK[who[0]],
             flip=(who[0] == 'b'))


def board(T, art, pos, lifted=None):
    """Every piece in pos on its square, far files first; `lifted` (piece, x, foot) is drawn last, in the air."""
    for sq in sorted(pos, key=lambda q: 'abcdefgh'.index(q[0])):
        x, foot = square_xy(art, sq)
        piece(T, art, pos[sq], x, foot)
    if lifted:
        piece(T, art, *lifted)


# ---- people. The face shows the whole table: two players on the stools, an onlooker behind each. The art comes close to the board,
# where only the players' forearms and hands reach in. Light from the low sun on the left: a capital letter is the lit tone.

def poly(T, pts, name, step, lit=1.0, keep=None):
    """A filled outline (panel points), its edge toward the sun lifted by `lit`."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i in range(len(pts)):
        c = ((ys[i] > YY) != (ys[j] > YY)) & (XX < (xs[j] - xs[i]) * (YY - ys[i]) / np.where(ys[j] == ys[i], 1e-9, ys[j] - ys[i]) + xs[i])
        on ^= c
        j = i
    if keep is not None:
        on &= keep
    edge = on & ~np.roll(on, 1, axis=1) | on & ~np.roll(on, 1, axis=0)
    T.put(on, name, step)
    T.put(edge, name, step + lit)
    return on


def limb(T, a, b, w, name, step, lit=1.2, keep=None):
    """A rounded rod from a to b, w px thick, lit along its upper-left side and shaded along the other."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    l2 = max(1e-9, dx * dx + dy * dy)
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / l2, 0, 1)
    qx, qy = XX - (ax + t * dx), YY - (ay + t * dy)
    on = np.hypot(qx, qy) <= w / 2.0
    if keep is not None:
        on &= keep
    nx, ny = -dy, dx
    if nx + ny > 0:
        nx, ny = -nx, -ny
    side = (qx * nx + qy * ny) / math.sqrt(l2)
    T.put(on, name, step + np.where(side > w / 2.0 - 1.0, lit, np.where(side < -(w / 2.0 - 1.0), -0.8 * lit, 0.0)))
    return on


def elbow(sh, hand, l1, l2, down=1):
    """Where the elbow goes for a shoulder and a hand, the arm bending downward."""
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]
    d = min(math.hypot(dx, dy), l1 + l2 - 1e-6)
    a = math.atan2(dy, dx)
    c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
    b = math.acos(max(-1, min(1, c)))
    s1, s2 = (sh[0] + l1 * math.cos(a + b), sh[1] + l1 * math.sin(a + b)), (sh[0] + l1 * math.cos(a - b), sh[1] + l1 * math.sin(a - b))
    return s1 if (s1[1] - s2[1]) * down > 0 else s2


# heads of 7-8 px for the face, drawn facing right (flipped for those facing left). h hair, H lit hair, S lit skin, s skin,
# d skin in shade, e eye, n nose, r ear, c collar
HEADS = {
    # an older man, close grey hair, deep brown skin, looking down at the board
    'elder': ['..hHHh..',
              '.hHHHHh.',
              'hhhhhSs.',
              'hhrSSeS.',
              '.hdSSSSn',
              '..dSSSs.',
              '...dSs..',
              '...cc...'],
    # a young woman, black hair drawn back into a low bun
    'young': ['..hhHH..',
              '.hhhHHh.',
              'bhhhhSs.',
              'bhrSSeS.',
              '.bdSSSSn',
              '..dSSSs.',
              '...dSs..',
              '...cc...'],
    # an older woman, grey hair in a short bob, looking down over the player's shoulder
    'aunt': ['..HHHh..',
             '.HHhhhh.',
             'HHhhhSs.',
             'HhhrSeS.',
             'HhhdSSSn',
             '.hhdSSs.',
             '...dSs..',
             '...cc...'],
    # a boy of about fourteen, short dark curls
    'teen': ['.hHhHh..',
             'hHhhhhh.',
             'hhhhhSs.',
             'hhrSSeS.',
             '.hdSSSSn',
             '..dSSSs.',
             '...dSs..',
             '...cc...'],
}
PEOPLE = {
    # who: (head, skin ramp, hair (ramp, step, lit step), coat ramp, trousers ramp, collar (ramp, step))
    'white': ('elder', SKIN_D, (GREY, 5.0, 7.4), NAVY, GREY, (NAVY, 3.0)),      # a pale blue windbreaker
    'black': ('young', SKIN_L, (HAIR, 0.8, 2.6), MUSTARD, DENIM, (MUSTARD, 6.0)),
    'aunt': ('aunt', SKIN_M, (GREY, 5.6, 7.8), LILAC, GREY, (LILAC, 5.0)),
    'teen': ('teen', SKIN_L, (HAIR, 1.2, 3.2), RUST, DENIM, (RUST, 4.4)),
}


def head(T, who, x, y, flip=False, eye=None):
    h, skin, (hr, hs, hl), coat, _, (cr, cs) = PEOPLE[who]
    dark = skin == SKIN_D
    ink = dict(h=(hr, hs), H=(hr, hl), b=(hr, hs - 0.6), S=(skin, 6.4 if dark else 6.0), s=(skin, 5.2 if dark else 4.8),
               d=(skin, 3.8 if dark else 3.4), e=(HAIR, 0.0), n=(skin, 6.0 if dark else 5.6), r=(skin, 4.0 if dark else 3.6),
               c=(cr, cs))
    T.sprite(HEADS[h], x, y + 7, ink, flip=flip)


def hand_face(T, x, y, skin):
    """A hand of 2 x 2 px at the face's scale: knuckles lit."""
    T.dot(x, y, skin, 6.6 if skin == SKIN_D else 6.2)
    T.dot(x + 1, y, skin, 5.6 if skin == SKIN_D else 5.4)
    T.dot(x, y + 1, skin, 4.8 if skin == SKIN_D else 4.4)
    T.dot(x + 1, y + 1, skin, 4.2 if skin == SKIN_D else 3.8)


def mirror_x(p):
    return (63 - p[0], p[1])


# the seated player on the left, in panel points; the one on the right is its mirror
SEAT = dict(head=(12, 25), shoulder=(13.5, 35.0), torso=[(9, 33), (15, 33), (17, 37), (15, 44), (13, 47), (5, 47), (4, 42), (6, 36)],
            thigh=((8, 46), (18.5, 47.5)), shin=((18.5, 47.5), (15.5, 60.5)), shoe=((13, 61), (17, 62)))


def player_face(T, who, hand, table, flip=False):
    """A player on a stool, hunched over the board, one hand at `hand` (top-left of the 2 x 2 hand)."""
    h, skin, _, coat, legs, _ = PEOPLE[who]
    f = mirror_x if flip else (lambda p: p)
    under = ~table
    # legs first, behind the table's slab
    (a, b), (c, d) = SEAT['shoe']
    sx0, sx1 = sorted((f((a, b))[0], f((c, d))[0]))
    T.put((XX >= sx0) & (XX <= sx1) & (YY >= b) & (YY <= d) & under, HAIR, 1.2)
    T.put((XX >= sx0) & (XX <= sx1) & (YY == b) & under, HAIR, 2.6)
    limb(T, f(SEAT['shin'][0]), f(SEAT['shin'][1]), 3.4, legs, 3.4, keep=under)
    limb(T, f(SEAT['thigh'][0]), f(SEAT['thigh'][1]), 4.2, legs, 3.8, keep=under)
    poly(T, [f(p) for p in SEAT['torso']], coat, 4.4, lit=1.6)
    hx, hy = SEAT['head']
    head(T, who, 63 - hx - 7 if flip else hx, hy, flip=flip)
    # the far arm rests on the table edge, forearm along it
    sh = f(SEAT['shoulder'])
    hand_pt = (hand[0] + 0.5, hand[1] + 0.5)
    el = elbow(sh, hand_pt, 8.0, 9.0)
    limb(T, sh, el, 3.0, coat, 4.6)
    limb(T, el, hand_pt, 2.6, coat, 5.0)
    hand_face(T, hand[0], hand[1], skin)


def onlooker_face(T, who, lean, flip=False):
    """A whole onlooker standing just behind a player's back, in the panel's side columns (0-9, or 54-63 mirrored), feet on the
    sand, bent forward at the hips with the hands clasped behind the back; `lean` 1 brings the head and shoulders a pixel in and
    down. Drawn facing right; the player in front, drawn after, hides a little of the hip."""
    h, skin, _, coat, legs, _ = PEOPLE[who]
    f = mirror_x if flip else (lambda p: p)
    d = lean
    foot = 58                                   # the sand a quarter metre behind the stools
    # legs: the back one straight, the front one a little forward, shoes toward the table
    for (hx, ax) in ((0.6, 0.4), (3.0, 3.4)):
        limb(T, f((hx, 35.0)), f((ax, foot - 1.0)), 2.4, legs, 3.6, lit=0.8)
    for x0 in (0, 3):
        for x in range(x0, x0 + 3):
            T.dot(*f((x, foot)), HAIR, 1.2)
        T.dot(*f((x0, foot - 1)), HAIR, 2.4)
    # the back slants from the hips up to the shoulders; the chest is toward the board
    body = [(1 + d, 23 + d), (6 + d, 23 + d), (7 + d, 26 + d), (5, 31), (4.5, 37), (-0.5, 37), (-1.5, 31), (-1, 27)]
    poly(T, [f(p) for p in body], coat, 4.4, lit=1.4)
    # the near arm runs back from the shoulder to the hands behind the back, its sleeve a shade darker than the coat
    limb(T, f((4 + d, 25 + d)), f((1.0, 32.0)), 2.0, coat, 3.2, lit=0.6)
    T.dot(*f((0, 32)), skin, 4.6)
    head(T, who, (56 - d) if flip else 1 + d, 15 + d, flip=flip)


# ---- the story, one a loop on a shared beat of three frames (16 beats). A blitz game: each knight jumps out and back, so the
# position after four moves is the one we started from. 4.Ng5 Na5 5.Nf3 Nc6. Each move takes four beats: the knight lifted and
# jumped two squares, set down one square to the side, the hand on its way to the clock, the clock tapped.

MOVES = [(0, 'w', 'f3', 'f5', 'g5'), (4, 'b', 'c6', 'a6', 'a5'), (8, 'w', 'g5', 'g3', 'f3'), (12, 'b', 'a5', 'c5', 'c6')]


LATE = {'w': 0, 'b': 1}                  # Black acts a frame after White, so their arms never move on the same step


def beat(k, side='w'):
    return ((k - LATE[side]) // 3) % 16


def position(k):
    """(the pieces on their squares, the piece in the air (piece, square) or None) at frame k. Black's two moves undo each other
    as White's do, so each side's moves can be laid by its own beat."""
    pos = dict(START)
    air = None
    for b0, who, a, mid, z in MOVES:
        b = beat(k, who)
        if b < b0:
            continue
        p = pos.pop(a)
        if b == b0:
            air = (p, mid)
        else:
            pos[z] = p
    return pos, air


TAPS = sorted((3 * b + LATE[who], who) for b, who in ((3, 'w'), (7, 'b'), (11, 'w'), (15, 'b')))


def clock_down(k):
    """Which button is down: the side that tapped last (Black at the end of the loop, so Black's at frame 0)."""
    down = TAPS[-1][1]
    for f, who in TAPS:
        if f <= k:
            down = who
    return down


def hands(b):
    """For each side, (pose, square or place): grip over a square (piece lifted or set), hover over a square, tap the clock, or
    on the way (a fraction between two places)."""
    w = {0: ('lift', 'f5'), 1: ('set', 'g5'), 2: ('way', ('g5', 'clock', 0.55)), 3: ('tap', 'clock'), 4: ('way', ('clock', 'g5', 0.4)),
         5: ('way', ('clock', 'g5', 0.75)), 6: ('hover', 'g5'), 7: ('hover', 'g5'), 8: ('lift', 'g3'), 9: ('set', 'f3'),
         10: ('way', ('f3', 'clock', 0.55)), 11: ('tap', 'clock'), 12: ('way', ('clock', 'f3', 0.4)), 13: ('way', ('clock', 'f3', 0.75)),
         14: ('hover', 'f3'), 15: ('hover', 'f3')}[b]
    k = {0: ('way', ('clock', 'c6', 0.4)), 1: ('way', ('clock', 'c6', 0.75)), 2: ('hover', 'c6'), 3: ('hover', 'c6'), 4: ('lift', 'a6'),
         5: ('set', 'a5'), 6: ('way', ('a5', 'clock', 0.55)), 7: ('tap', 'clock'), 8: ('way', ('clock', 'a5', 0.4)),
         9: ('way', ('clock', 'a5', 0.75)), 10: ('hover', 'a5'), 11: ('hover', 'a5'), 12: ('lift', 'c5'), 13: ('set', 'c6'),
         14: ('way', ('c6', 'clock', 0.55)), 15: ('tap', 'clock')}[b]
    return w, k


def hand_at(art, side, pose):
    """The top-left corner of a hand for a pose."""
    kind, where = pose
    if kind == 'way':
        a, z, f = where
        pa, pz = hand_at(art, side, ('hover', a) if a != 'clock' else ('tap', a)), hand_at(art, side, ('hover', z) if z != 'clock' else ('tap', z))
        return (pa[0] + (pz[0] - pa[0]) * f, pa[1] + (pz[1] - pa[1]) * f)
    if where == 'clock':
        bx, by = to_panel(art, *clock_point(BUTTONS[side], CLOCK['h'] + 0.026, 0.0))
        if art:
            return (bx - (3.0 if side == 'w' else 6.0), by - 3.0)
        return (bx - 1, max(28.0, by - 2))
    if kind == 'hover' and not art:
        return (20.0, 40.0) if side == 'w' else (42.0, 40.0)      # at 1x the waiting hand rests on the table beside the board
    x, foot = square_xy(art, where)
    lift = {'lift': 1, 'set': 0, 'hover': 0}[kind]
    if art:
        hov = 2 if kind == 'hover' else 0
        return (x - 5 - hov if side == 'w' else x + 3 + hov, foot - 6 - 5 * lift - hov)
    return (x, foot - 3 - 2 * lift - (1 if kind == 'hover' else 0))


ART_HANDS = {
    # from the left, holding the knight by its back: the fingers curl over its mane, its head and muzzle stay in sight
    'grip': ['.sSSSs.',
             'dsSSSSS',
             'dsSSSSd',
             '.dsSSd.',
             '....dd.'],
    'tap': ['..sSSSSs.',
            '.dsSSSSSs',
            '.dsSSSSSd',
            '..ddddddd'],
}


def art_arm(T, side, pose):
    """A player's forearm and hand reaching in from the panel's side. Returns the finger pixels, laid again over the piece."""
    who = 'white' if side == 'w' else 'black'
    _, skin, _, coat, _, (cr, cs) = PEOPLE[who]
    hx, hy = hand_at(True, side, pose)
    hx, hy = int(math.floor(hx + 0.5)), int(math.floor(hy + 0.5))
    rows = ART_HANDS['tap' if pose[0] == 'tap' else 'grip']
    w = len(rows[0])
    sgn = 1 if side == 'w' else -1
    wrist = (hx + 0.5, hy + 1.5) if side == 'w' else (hx + w - 1.5, hy + 1.5)
    # the shoulder stays put off the panel's upper side; the arm runs nearly straight from it, the forearm 22 px long
    sh = (-14.0, 10.0) if side == 'w' else (77.0, 10.0)
    dx, dy = sh[0] - wrist[0], sh[1] - wrist[1]
    dd = math.hypot(dx, dy)
    el = (wrist[0] + 26 * dx / dd, wrist[1] + 26 * dy / dd + 2.0)
    lift_coat = 1.0 if side == 'w' else 0.0                  # the pale windbreaker sits close to the stone's lightness
    limb(T, sh, el, 7.6, coat, 5.4 + lift_coat)
    limb(T, el, wrist, 6.2, coat, 6.0 + lift_coat)
    limb(T, (wrist[0] - sgn * 1.0, wrist[1]), (wrist[0] - sgn * 1.0, wrist[1]), 4.6, cr, cs + 1.0)
    dark = skin == SKIN_D
    ink = dict(S=(skin, 6.6 if dark else 6.2), s=(skin, 5.2 if dark else 4.8), d=(skin, 3.6 if dark else 3.2))
    T.sprite(rows, hx, hy + len(rows) - 1, ink, flip=(side == 'b'))
    fingers = []
    if pose[0] in ('lift', 'set'):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if side == 'b' else row):
                if ch in ink and (i >= 5 if side == 'w' else i <= 1):
                    fingers.append((hx + i, hy + j) + ink[ch])
    return fingers


def picture(art, k=0):
    b = beat(k)
    down = clock_down(k)
    base = SCENES.get((art, down)) or scene(art, down)
    T = base.copy()
    table = base.name == base.index(STONE)
    pos, air = position(k)
    wpose, bpose = hands(b)[0], hands(beat(k, 'b'))[1]
    if not art:
        onlooker_face(T, 'teen', 1)
        onlooker_face(T, 'aunt', 1 if 1 <= beat(k, 'b') <= 12 else 0, flip=True)
    lifted = None
    if air:
        x, foot = square_xy(art, air[1])
        lifted = (air[0], x, foot - (5 if art else 2))
    board(T, art, pos, lifted)
    if art:
        for side, pose in (('w', wpose), ('b', bpose)):
            fingers = art_arm(T, side, pose)
            if fingers:
                held = air[1] if pose[0] == 'lift' else pose[1]
                x, foot = square_xy(True, held)
                piece(T, True, air[0] if pose[0] == 'lift' else pos[held], x, foot - (5 if pose[0] == 'lift' else 0))
                for fx, fy, r, st in fingers:
                    T.dot(fx, fy, r, st)
    else:
        wx, wy = hand_at(False, 'w', wpose)
        bx, by = hand_at(False, 'b', bpose)
        player_face(T, 'white', (int(math.floor(wx + 0.5)), int(math.floor(wy + 0.5))), table & (YY >= 32))
        player_face(T, 'black', (int(math.floor(bx + 0.5)), int(math.floor(by + 0.5))), table & (YY >= 32), flip=True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'game')


def ground():
    """The face's ground behind the clock and date as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(4, 26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'shade': ground()})
    pk.finish(problems, code)
